#!/usr/bin/env python3
"""
Auditor completo de SEO, GEO, HTML, Schema.org JSON-LD, links internos e regras do projeto.
Valida 100% das páginas comerciais de siteprofissional.pro antes do deploy.
"""

from __future__ import annotations

import json
import re
import sys
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from typing import List, Tuple

ROOT = Path(__file__).resolve().parent.parent
DOMAIN = "https://siteprofissional.pro"
GA_ID = "G-0HMR2DE2SL"

VOID_TAGS = {
    "area", "base", "br", "col", "embed", "hr", "img", "input",
    "link", "meta", "param", "source", "track", "wbr",
}


class PageInspector(HTMLParser):
    """Parser HTML5 leve para validar tags, headings, imagens, links e scripts JSON-LD."""

    def __init__(self) -> None:
        super().__init__()
        self.stack: List[str] = []
        self.balance_errors: List[str] = []
        self.in_title = False
        self.title_parts: List[str] = []
        self.in_jsonld = False
        self.jsonld_blocks: List[str] = []
        self._current_jsonld: List[str] = []
        self.meta_desc = ""
        self.meta_robots = ""
        self.canonical = ""
        self.h1_count = 0
        self.links: List[Tuple[str, dict]] = []
        self.images: List[dict] = []
        self.sources: List[dict] = []

    def handle_starttag(self, tag: str, attrs: List[Tuple[str, str | None]]) -> None:
        attr_map = {k: (v or "") for k, v in attrs}
        if tag not in VOID_TAGS:
            self.stack.append(tag)
        if tag == "title":
            self.in_title = True
        elif tag == "h1":
            self.h1_count += 1
        elif tag == "meta":
            name = attr_map.get("name", "").lower()
            if name == "description":
                self.meta_desc = attr_map.get("content", "")
            elif name == "robots":
                self.meta_robots = attr_map.get("content", "")
        elif tag == "link" and attr_map.get("rel", "").lower() == "canonical":
            self.canonical = attr_map.get("href", "")
        elif tag == "script" and attr_map.get("type", "").lower() == "application/ld+json":
            self.in_jsonld = True
            self._current_jsonld = []
        elif tag == "a":
            self.links.append((attr_map.get("href", ""), attr_map))
        elif tag == "img":
            self.images.append(attr_map)
        elif tag == "source":
            self.sources.append(attr_map)

    def handle_endtag(self, tag: str) -> None:
        if tag == "title":
            self.in_title = False
        elif tag == "script" and self.in_jsonld:
            self.in_jsonld = False
            self.jsonld_blocks.append("".join(self._current_jsonld))
        if tag in VOID_TAGS:
            return
        if not self.stack or self.stack[-1] != tag:
            self.balance_errors.append(f"Fechamento inesperado </{tag}> (topo={self.stack[-1] if self.stack else 'vazio'})")
        else:
            self.stack.pop()

    def handle_data(self, data: str) -> None:
        if self.in_title:
            self.title_parts.append(data)
        if self.in_jsonld:
            self._current_jsonld.append(data)


def resolve_internal_path(href: str) -> bool:
    """Verifica se uma URL interna absoluta (começando com '/') existe como arquivo estático."""
    clean = href.split("#", 1)[0].split("?", 1)[0]
    if not clean or clean == "/":
        return (ROOT / "index.html").is_file()
    rel = clean.lstrip("/")
    p = ROOT / rel
    if p.is_file():
        return True
    if (p / "index.html").is_file():
        return True
    return False


def audit_html(path: Path, is_404: bool = False) -> List[str]:
    errors: List[str] = []
    rel = path.relative_to(ROOT).as_posix()
    raw = path.read_text(encoding="utf-8")

    inspector = PageInspector()
    inspector.feed(raw)
    if inspector.stack:
        inspector.balance_errors.append(f"Tags não fechadas: {inspector.stack}")
    for err in inspector.balance_errors:
        errors.append(f"[{rel}] HTML desbalanceado: {err}")

    title = "".join(inspector.title_parts).strip()
    desc = inspector.meta_desc.strip()

    if inspector.h1_count != 1:
        errors.append(f"[{rel}] Esperado 1 <h1>, encontrado {inspector.h1_count}")

    if not is_404:
        if not (50 <= len(title) <= 60):
            errors.append(f"[{rel}] <title> fora de 50-60 chars ({len(title)}): {title}")
        if not (140 <= len(desc) <= 158):
            errors.append(f"[{rel}] <meta description> fora de 140-158 chars ({len(desc)}): {desc}")
        if not inspector.canonical.startswith(DOMAIN):
            errors.append(f"[{rel}] Canonical inválido/ausente: {inspector.canonical}")
        if not inspector.jsonld_blocks:
            errors.append(f"[{rel}] Sem bloco JSON-LD Schema.org")
        for idx, blk in enumerate(inspector.jsonld_blocks):
            try:
                json.loads(blk)
            except json.JSONDecodeError as exc:
                errors.append(f"[{rel}] JSON-LD #{idx+1} inválido: {exc}")
        if GA_ID not in raw:
            errors.append(f"[{rel}] GA4 {GA_ID} ausente")
        if "G-XXXXXXXXXX" in raw:
            errors.append(f"[{rel}] Placeholder G-XXXXXXXXXX ainda presente!")
        if "https://wa.me/5514997715865?text=" not in raw:
            errors.append(f"[{rel}] Link WhatsApp personalizado ausente")
        if "bit.ly/3NFNl6U" in raw:
            errors.append(f"[{rel}] Link genérico bit.ly/3NFNl6U ainda presente")
    else:
        if "noindex" not in inspector.meta_robots.lower():
            errors.append(f"[{rel}] 404.html precisa de meta robots noindex")

    # Valida imagens e sources
    for img in inspector.images:
        src = img.get("src", "")
        if not img.get("alt", "").strip():
            errors.append(f"[{rel}] <img> sem alt: {src}")
        if not img.get("width") or not img.get("height"):
            errors.append(f"[{rel}] <img> sem width/height: {src}")
        if src.startswith("/") and not resolve_internal_path(src):
            errors.append(f"[{rel}] <img> quebrada: {src}")
    for src_tag in inspector.sources:
        srcset = src_tag.get("srcset", "")
        if srcset.startswith("/") and not resolve_internal_path(srcset):
            errors.append(f"[{rel}] <source srcset> quebrado: {srcset}")

    # Valida links internos e segurança target="_blank"
    for href, attrs in inspector.links:
        if href.startswith("/") and not resolve_internal_path(href):
            errors.append(f"[{rel}] Link interno quebrado: {href}")
        if attrs.get("target") == "_blank":
            rel_val = attrs.get("rel", "")
            if "noopener" not in rel_val:
                errors.append(f"[{rel}] Link target='_blank' sem rel='noopener': {href}")

    # Regra global obrigatória do rodapé
    if "SITE DESENVOLVIDO POR" not in raw or "SITEPROFISSIONAL.PRO" not in raw:
        errors.append(f"[{rel}] Rodapé obrigatório 'SITE DESENVOLVIDO POR SITEPROFISSIONAL.PRO' ausente")
    if not re.search(r'href="https://siteprofissional\.pro"[^>]*color:\s*#2563EB', raw, re.IGNORECASE):
        errors.append(f"[{rel}] Link azul obrigatório para https://siteprofissional.pro não encontrado no rodapé")

    return errors


def audit_sitemap() -> List[str]:
    errors: List[str] = []
    sm = ROOT / "sitemap.xml"
    if not sm.is_file():
        return ["sitemap.xml ausente"]
    try:
        tree = ET.parse(sm)
    except ET.ParseError as exc:
        return [f"sitemap.xml XML inválido: {exc}"]
    root = tree.getroot()
    ns = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    urls = root.findall("sm:url", ns)
    if len(urls) < 80:
        errors.append(f"sitemap.xml tem menos URLs que o esperado: {len(urls)}")
    seen = set()
    for url_el in urls:
        loc = (url_el.findtext("sm:loc", default="", namespaces=ns) or "").strip()
        if loc in seen:
            errors.append(f"sitemap.xml URL duplicada: {loc}")
        seen.add(loc)
        if not loc.startswith(DOMAIN):
            errors.append(f"sitemap.xml URL fora do domínio: {loc}")
            continue
        rel = loc[len(DOMAIN):]
        if not resolve_internal_path(rel):
            errors.append(f"sitemap.xml aponta para rota inexistente: {loc}")
    return errors


def audit_geo_and_robots() -> List[str]:
    errors: List[str] = []
    for fname in ["robots.txt", "llms.txt", "llms-full.txt", "CNAME"]:
        p = ROOT / fname
        if not p.is_file() or p.stat().st_size == 0:
            errors.append(f"Arquivo raiz obrigatório ausente/vazio: {fname}")

    robots = (ROOT / "robots.txt").read_text(encoding="utf-8")
    for bot in ["OAI-SearchBot", "ChatGPT-User", "PerplexityBot", "Claude-SearchBot", "GPTBot", "ClaudeBot", "Google-Extended"]:
        if bot not in robots:
            errors.append(f"robots.txt não declara explicitamente crawler de IA: {bot}")
    if "Sitemap: https://siteprofissional.pro/sitemap.xml" not in robots:
        errors.append("robots.txt sem diretiva Sitemap canônica")

    if (ROOT / "local-seo-ourinhos-landing-page.md").exists():
        errors.append("Arquivo interno local-seo-ourinhos-landing-page.md ainda está exposto na raiz!")
    return errors


def main() -> None:
    pages = [
        ROOT / "index.html",
        ROOT / "criacao-de-sites" / "index.html",
        ROOT / "pentest" / "index.html",
        ROOT / "programador" / "index.html",
    ]
    pages.extend(sorted((ROOT / "programador").glob("*/index.html")))
    pages.extend(sorted((ROOT / "pentest").glob("*/index.html")))

    all_errors: List[str] = []
    for page in pages:
        all_errors.extend(audit_html(page, is_404=False))
    all_errors.extend(audit_html(ROOT / "404.html", is_404=True))
    all_errors.extend(audit_sitemap())
    all_errors.extend(audit_geo_and_robots())

    print(f"Páginas comerciais auditadas: {len(pages)} (+ 404.html, sitemap.xml, robots.txt, llms.txt, llms-full.txt)")
    if all_errors:
        print(f"FALHAS ENCONTRADAS ({len(all_errors)}):")
        for e in all_errors[:50]:
            print("  -", e)
        sys.exit(1)

    print("AUDITORIA 100% APROVADA: 0 falhas críticas, 0 links quebrados, 0 erros de JSON-LD/HTML/SEO/GEO!")


if __name__ == "__main__":
    main()
