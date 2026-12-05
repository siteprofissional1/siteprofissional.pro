#!/usr/bin/env python3
"""
Gerador estático de páginas locais de SEO + GEO para siteprofissional.pro.

Gera arquivos 100% HTML/CSS/JS estáticos para GitHub Pages:
- /programador/index.html (hub nacional de atendimento em todo o Brasil)
- /programador/<cidade>/index.html (58 praças estratégicas de Criação de Sites)
- /pentest/<cidade>/index.html (20 polos empresariais estratégicos de Pentest Web)

Mantém todas as regras do projeto:
- Identidade visual (#2563EB, #16A34A, #F8FAFC, #0F172A, Inter)
- Zero dados falsos (sede real em Ourinhos/SP + areaServed para atendimento nacional)
- <title> entre 50 e 60 caracteres e <meta name="description"> entre 140 e 158 caracteres
- Schema.org JSON-LD completo (WebPage, BreadcrumbList, Service/ProfessionalService, FAQPage)
- Rodapé obrigatório: SITE DESENVOLVIDO POR SITEPROFISSIONAL.PRO (link azul)
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Dict, List
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
DATE_MODIFIED = "2026-12-05"
DOMAIN = "https://siteprofissional.pro"
GA_ID = "G-0HMR2DE2SL"
WHATSAPP_NUMBER = "5514997715865"


def make_whatsapp_url(message: str) -> str:
    """Monta o link oficial do WhatsApp com mensagem personalizada por página/cidade."""
    return f"https://wa.me/{WHATSAPP_NUMBER}?text={quote(message, safe='')}"

# Catálogo oficial das 58 cidades estratégicas (32 originais + 26 novos polos)
CITIES: List[Dict] = [
    # --- GRUPO 1: SEDE E POLO REGIONAL (10 cidades) ---
    {
        "slug": "ourinhos",
        "name": "Ourinhos",
        "uf": "SP",
        "state": "São Paulo",
        "prep": "em",
        "group": "regional",
        "pentest": True,
        "is_hq": True,
        "region_label": "Centro-Oeste Paulista e Norte Pioneiro",
        "profile": "comércio regional, clínicas de saúde, escritórios, prestadores de serviços e empresas do agronegócio e logística",
        "neighbors": ["assis", "santa-cruz-do-rio-pardo", "bauru", "londrina"],
    },
    {
        "slug": "bauru",
        "name": "Bauru",
        "uf": "SP",
        "state": "São Paulo",
        "prep": "em",
        "group": "regional",
        "pentest": True,
        "region_label": "Centro-Oeste Paulista",
        "profile": "polo universitário, clínicas médicas e odontológicas, comércio forte, serviços especializados e indústrias",
        "neighbors": ["ourinhos", "marilia", "botucatu", "assis"],
    },
    {
        "slug": "assis",
        "name": "Assis",
        "uf": "SP",
        "state": "São Paulo",
        "prep": "em",
        "group": "regional",
        "pentest": False,
        "region_label": "Vale do Paranapanema",
        "profile": "empresas do agronegócio, comércio local, clínicas, profissionais liberais e prestadores de serviços",
        "neighbors": ["ourinhos", "marilia", "presidente-prudente", "bauru"],
    },
    {
        "slug": "marilia",
        "name": "Marília",
        "uf": "SP",
        "state": "São Paulo",
        "prep": "em",
        "group": "regional",
        "pentest": True,
        "region_label": "Centro-Oeste Paulista",
        "profile": "indústria alimentícia, empresas de tecnologia, setor de saúde, ensino superior e comércio regional",
        "neighbors": ["bauru", "assis", "ourinhos", "presidente-prudente"],
    },
    {
        "slug": "presidente-prudente",
        "name": "Presidente Prudente",
        "uf": "SP",
        "state": "São Paulo",
        "prep": "em",
        "group": "regional",
        "pentest": False,
        "region_label": "Oeste Paulista",
        "profile": "comércio de referência regional, setor imobiliário, clínicas, agronegócio e serviços corporativos",
        "neighbors": ["assis", "marilia", "ourinhos", "londrina"],
    },
    {
        "slug": "botucatu",
        "name": "Botucatu",
        "uf": "SP",
        "state": "São Paulo",
        "prep": "em",
        "group": "regional",
        "pentest": False,
        "region_label": "Centro-Sul Paulista",
        "profile": "polo universitário e aeronáutico, clínicas médicas, empresas de inovação, serviços e comércio local",
        "neighbors": ["bauru", "ourinhos", "sorocaba", "piracicaba"],
    },
    {
        "slug": "santa-cruz-do-rio-pardo",
        "name": "Santa Cruz do Rio Pardo",
        "uf": "SP",
        "state": "São Paulo",
        "prep": "em",
        "group": "regional",
        "pentest": False,
        "region_label": "Região de Ourinhos/SP",
        "profile": "agroindústrias, comércio tradicional, consultórios, escritórios e prestadores de serviços locais",
        "neighbors": ["ourinhos", "bauru", "assis", "botucatu"],
    },
    {
        "slug": "birigui",
        "name": "Birigui",
        "uf": "SP",
        "state": "São Paulo",
        "prep": "em",
        "group": "regional",
        "pentest": False,
        "region_label": "Noroeste Paulista",
        "profile": "polo industrial calçadista, comércio, fornecedores B2B, clínicas e profissionais autônomos",
        "neighbors": ["sao-jose-do-rio-preto", "marilia", "bauru", "presidente-prudente"],
    },
    {
        "slug": "londrina",
        "name": "Londrina",
        "uf": "PR",
        "state": "Paraná",
        "prep": "em",
        "group": "regional",
        "pentest": True,
        "region_label": "Norte do Paraná",
        "profile": "polo de tecnologia e startups, clínicas de saúde, agronegócio, advocacia e comércio forte",
        "neighbors": ["maringa", "ourinhos", "curitiba", "presidente-prudente"],
    },
    {
        "slug": "maringa",
        "name": "Maringá",
        "uf": "PR",
        "state": "Paraná",
        "prep": "em",
        "group": "regional",
        "pentest": False,
        "region_label": "Noroeste do Paraná",
        "profile": "empresas de software, cooperativas, comércio estruturado, clínicas e escritórios corporativos",
        "neighbors": ["londrina", "cascavel", "curitiba", "ourinhos"],
    },
    # --- GRUPO 2: GRANDES POLOS ECONÔMICOS E METROPOLITANOS (21 cidades) ---
    {
        "slug": "campinas",
        "name": "Campinas",
        "uf": "SP",
        "state": "São Paulo",
        "prep": "em",
        "group": "polos",
        "pentest": True,
        "region_label": "Região Metropolitana de Campinas",
        "profile": "polo tecnológico e industrial, empresas B2B, clínicas especializadas, advocacia e serviços corporativos",
        "neighbors": ["jundiai", "piracicaba", "sorocaba", "sao-paulo"],
    },
    {
        "slug": "ribeirao-preto",
        "name": "Ribeirão Preto",
        "uf": "SP",
        "state": "São Paulo",
        "prep": "em",
        "group": "polos",
        "pentest": True,
        "region_label": "Nordeste Paulista",
        "profile": "agronegócio de alto valor, clínicas médicas de referência, escritórios jurídicos, franquias e empresas B2B",
        "neighbors": ["sao-jose-do-rio-preto", "campinas", "bauru", "uberlandia"],
    },
    {
        "slug": "sorocaba",
        "name": "Sorocaba",
        "uf": "SP",
        "state": "São Paulo",
        "prep": "em",
        "group": "polos",
        "pentest": True,
        "region_label": "Região Metropolitana de Sorocaba",
        "profile": "parque industrial diversificado, logística, comércio regional, clínicas e prestadores de serviços",
        "neighbors": ["campinas", "jundiai", "sao-paulo", "botucatu"],
    },
    {
        "slug": "sao-jose-dos-campos",
        "name": "São José dos Campos",
        "uf": "SP",
        "state": "São Paulo",
        "prep": "em",
        "group": "polos",
        "pentest": True,
        "region_label": "Vale do Paraíba",
        "profile": "polo aeroespacial e tecnológico, indústrias, empresas de engenharia, clínicas e serviços B2B",
        "neighbors": ["sao-paulo", "guarulhos", "campinas", "santos"],
    },
    {
        "slug": "santos",
        "name": "Santos",
        "uf": "SP",
        "state": "São Paulo",
        "prep": "em",
        "group": "polos",
        "pentest": False,
        "region_label": "Baixada Santista",
        "profile": "comércio exterior, logística portuária, turismo, clínicas, advocacia e empresas de serviços",
        "neighbors": ["sao-paulo", "sao-bernardo-do-campo", "santo-andre", "sao-jose-dos-campos"],
    },
    {
        "slug": "jundiai",
        "name": "Jundiaí",
        "uf": "SP",
        "state": "São Paulo",
        "prep": "em",
        "group": "polos",
        "pentest": False,
        "region_label": "Aglomeração Urbana de Jundiaí",
        "profile": "centros logísticos, indústrias, comércio qualificado, clínicas e consultorias empresariais",
        "neighbors": ["campinas", "sorocaba", "sao-paulo", "barueri"],
    },
    {
        "slug": "piracicaba",
        "name": "Piracicaba",
        "uf": "SP",
        "state": "São Paulo",
        "prep": "em",
        "group": "polos",
        "pentest": False,
        "region_label": "Região Metropolitana de Piracicaba",
        "profile": "setor sucroenergético, tecnologia agrícola (AgTech), indústrias, clínicas e comércio local",
        "neighbors": ["campinas", "sorocaba", "bauru", "botucatu"],
    },
    {
        "slug": "sao-jose-do-rio-preto",
        "name": "São José do Rio Preto",
        "uf": "SP",
        "state": "São Paulo",
        "prep": "em",
        "group": "polos",
        "pentest": False,
        "region_label": "Noroeste Paulista",
        "profile": "polo médico-hospitalar, comércio atacadista e varejista, agronegócio e serviços profissionais",
        "neighbors": ["ribeirao-preto", "birigui", "bauru", "uberlandia"],
    },
    {
        "slug": "barueri",
        "name": "Barueri",
        "uf": "SP",
        "state": "São Paulo",
        "prep": "em",
        "group": "polos",
        "pentest": True,
        "region_label": "Alphaville e Oeste da Grande SP",
        "profile": "sedes corporativas em Alphaville, empresas de tecnologia, consultorias financeiras, saúde e serviços B2B",
        "neighbors": ["sao-paulo", "osasco", "jundiai", "sorocaba"],
    },
    {
        "slug": "guarulhos",
        "name": "Guarulhos",
        "uf": "SP",
        "state": "São Paulo",
        "prep": "em",
        "group": "polos",
        "pentest": False,
        "region_label": "Grande São Paulo",
        "profile": "indústrias, transportadoras, comércio de grande porte, clínicas e prestadores de serviços",
        "neighbors": ["sao-paulo", "sao-jose-dos-campos", "santo-andre", "osasco"],
    },
    {
        "slug": "osasco",
        "name": "Osasco",
        "uf": "SP",
        "state": "São Paulo",
        "prep": "em",
        "group": "polos",
        "pentest": False,
        "region_label": "Oeste da Grande São Paulo",
        "profile": "empresas de tecnologia, setor financeiro, comércio dinâmico, clínicas e serviços corporativos",
        "neighbors": ["sao-paulo", "barueri", "guarulhos", "sao-bernardo-do-campo"],
    },
    {
        "slug": "santo-andre",
        "name": "Santo André",
        "uf": "SP",
        "state": "São Paulo",
        "prep": "em",
        "group": "polos",
        "pentest": False,
        "region_label": "Região do Grande ABC",
        "profile": "indústria, comércio forte, clínicas médicas, escritórios contábeis e jurídicos e prestadores de serviços",
        "neighbors": ["sao-bernardo-do-campo", "sao-paulo", "guarulhos", "santos"],
    },
    {
        "slug": "sao-bernardo-do-campo",
        "name": "São Bernardo do Campo",
        "uf": "SP",
        "state": "São Paulo",
        "prep": "em",
        "group": "polos",
        "pentest": False,
        "region_label": "Região do Grande ABC",
        "profile": "indústria automotiva e metalúrgica, empresas B2B, clínicas, comércio e serviços técnicos",
        "neighbors": ["santo-andre", "sao-paulo", "santos", "osasco"],
    },
    {
        "slug": "uberlandia",
        "name": "Uberlândia",
        "uf": "MG",
        "state": "Minas Gerais",
        "prep": "em",
        "group": "polos",
        "pentest": False,
        "region_label": "Triângulo Mineiro",
        "profile": "hub logístico nacional, atacadistas, agronegócio, empresas de TI, clínicas e comércio regional",
        "neighbors": ["belo-horizonte", "ribeirao-preto", "goiania", "sao-jose-do-rio-preto"],
    },
    {
        "slug": "juiz-de-fora",
        "name": "Juiz de Fora",
        "uf": "MG",
        "state": "Minas Gerais",
        "prep": "em",
        "group": "polos",
        "pentest": False,
        "region_label": "Zona da Mata Mineira",
        "profile": "setor educacional, clínicas de saúde, comércio regional, indústria e profissionais liberais",
        "neighbors": ["belo-horizonte", "rio-de-janeiro", "niteroi", "uberlandia"],
    },
    {
        "slug": "joinville",
        "name": "Joinville",
        "uf": "SC",
        "state": "Santa Catarina",
        "prep": "em",
        "group": "polos",
        "pentest": False,
        "region_label": "Norte Catarinense",
        "profile": "polo industrial e metalmecânico, empresas de software, logística, clínicas e comércio forte",
        "neighbors": ["blumenau", "florianopolis", "curitiba", "ponta-grossa"],
    },
    {
        "slug": "blumenau",
        "name": "Blumenau",
        "uf": "SC",
        "state": "Santa Catarina",
        "prep": "em",
        "group": "polos",
        "pentest": False,
        "region_label": "Vale do Itajaí",
        "profile": "polo de tecnologia (Vale do Software), indústria têxtil, comércio, clínicas e serviços B2B",
        "neighbors": ["joinville", "florianopolis", "curitiba", "caxias-do-sul"],
    },
    {
        "slug": "caxias-do-sul",
        "name": "Caxias do Sul",
        "uf": "RS",
        "state": "Rio Grande do Sul",
        "prep": "em",
        "group": "polos",
        "pentest": False,
        "region_label": "Serra Gaúcha",
        "profile": "polo metalmecânico, vinícolas e turismo, empresas exportadoras, clínicas e comércio regional",
        "neighbors": ["porto-alegre", "florianopolis", "blumenau", "joinville"],
    },
    {
        "slug": "niteroi",
        "name": "Niterói",
        "uf": "RJ",
        "state": "Rio de Janeiro",
        "prep": "em",
        "group": "polos",
        "pentest": False,
        "region_label": "Região Metropolitana do Rio de Janeiro",
        "profile": "clínicas médicas, escritórios de advocacia, setor naval e offshore, imóveis e serviços locais",
        "neighbors": ["rio-de-janeiro", "juiz-de-fora", "vitoria", "sao-paulo"],
    },
    {
        "slug": "cascavel",
        "name": "Cascavel",
        "uf": "PR",
        "state": "Paraná",
        "prep": "em",
        "group": "polos",
        "pentest": False,
        "region_label": "Oeste do Paraná",
        "profile": "agronegócio de referência, cooperativas, saúde, comércio regional e prestadores de serviços",
        "neighbors": ["maringa", "londrina", "ponta-grossa", "curitiba"],
    },
    {
        "slug": "ponta-grossa",
        "name": "Ponta Grossa",
        "uf": "PR",
        "state": "Paraná",
        "prep": "em",
        "group": "polos",
        "pentest": False,
        "region_label": "Campos Gerais do Paraná",
        "profile": "indústrias, logística rodoviária, agronegócio, comércio local e serviços especializados",
        "neighbors": ["curitiba", "londrina", "maringa", "cascavel"],
    },
    # --- GRUPO 3: TODAS AS 27 CAPITAIS DO BRASIL ---
    {
        "slug": "sao-paulo",
        "name": "São Paulo",
        "uf": "SP",
        "state": "São Paulo",
        "prep": "em",
        "group": "capitais",
        "pentest": True,
        "region_label": "Capital Paulista",
        "profile": "maior centro financeiro e corporativo do país, startups, escritórios, clínicas e empresas de alto crescimento",
        "neighbors": ["barueri", "campinas", "guarulhos", "osasco"],
    },
    {
        "slug": "rio-de-janeiro",
        "name": "Rio de Janeiro",
        "uf": "RJ",
        "state": "Rio de Janeiro",
        "prep": "no",
        "group": "capitais",
        "pentest": True,
        "region_label": "Capital Fluminense",
        "profile": "empresas de serviços, energia, turismo, clínicas, escritórios jurídicos e negócios digitais",
        "neighbors": ["niteroi", "sao-paulo", "belo-horizonte", "vitoria"],
    },
    {
        "slug": "belo-horizonte",
        "name": "Belo Horizonte",
        "uf": "MG",
        "state": "Minas Gerais",
        "prep": "em",
        "group": "capitais",
        "pentest": True,
        "region_label": "Capital Mineira",
        "profile": "ecossistema de inovação (San Pedro Valley), clínicas médicas, engenharia, advocacia e empresas B2B",
        "neighbors": ["uberlandia", "juiz-de-fora", "sao-paulo", "rio-de-janeiro"],
    },
    {
        "slug": "vitoria",
        "name": "Vitória",
        "uf": "ES",
        "state": "Espírito Santo",
        "prep": "em",
        "group": "capitais",
        "pentest": False,
        "region_label": "Capital Capixaba",
        "profile": "comércio exterior, logística portuária, serviços corporativos, clínicas e negócios locais",
        "neighbors": ["rio-de-janeiro", "belo-horizonte", "niteroi", "salvador"],
    },
    {
        "slug": "curitiba",
        "name": "Curitiba",
        "uf": "PR",
        "state": "Paraná",
        "prep": "em",
        "group": "capitais",
        "pentest": True,
        "region_label": "Capital Paranaense",
        "profile": "polo de tecnologia, indústrias, clínicas especializadas, escritórios e empresas de serviços",
        "neighbors": ["londrina", "ponta-grossa", "joinville", "florianopolis"],
    },
    {
        "slug": "florianopolis",
        "name": "Florianópolis",
        "uf": "SC",
        "state": "Santa Catarina",
        "prep": "em",
        "group": "capitais",
        "pentest": True,
        "region_label": "Capital Catarinense",
        "profile": "Ilha do Silício brasileira, empresas de software, SaaS, turismo qualificado e clínicas",
        "neighbors": ["joinville", "blumenau", "curitiba", "porto-alegre"],
    },
    {
        "slug": "porto-alegre",
        "name": "Porto Alegre",
        "uf": "RS",
        "state": "Rio Grande do Sul",
        "prep": "em",
        "group": "capitais",
        "pentest": True,
        "region_label": "Capital Gaúcha",
        "profile": "parques tecnológicos, empresas corporativas, saúde, advocacia, comércio e indústria",
        "neighbors": ["caxias-do-sul", "florianopolis", "curitiba", "sao-paulo"],
    },
    {
        "slug": "brasilia",
        "name": "Brasília",
        "uf": "DF",
        "state": "Distrito Federal",
        "prep": "em",
        "group": "capitais",
        "pentest": True,
        "region_label": "Distrito Federal",
        "profile": "escritórios de advocacia, consultorias, clínicas de alto padrão, tecnologia e empresas prestadoras de serviços",
        "neighbors": ["goiania", "belo-horizonte", "uberlandia", "sao-paulo"],
    },
    {
        "slug": "goiania",
        "name": "Goiânia",
        "uf": "GO",
        "state": "Goiás",
        "prep": "em",
        "group": "capitais",
        "pentest": True,
        "region_label": "Capital Goiana",
        "profile": "agronegócio, moda e confecção, clínicas médicas, construção civil e serviços empresariais",
        "neighbors": ["brasilia", "uberlandia", "cuiaba", "campo-grande"],
    },
    {
        "slug": "campo-grande",
        "name": "Campo Grande",
        "uf": "MS",
        "state": "Mato Grosso do Sul",
        "prep": "em",
        "group": "capitais",
        "pentest": False,
        "region_label": "Capital Sul-Mato-Grossense",
        "profile": "agronegócio, pecuária, comércio regional, clínicas e prestadores de serviços especializados",
        "neighbors": ["cuiaba", "presidente-prudente", "goiania", "londrina"],
    },
    {
        "slug": "cuiaba",
        "name": "Cuiabá",
        "uf": "MT",
        "state": "Mato Grosso",
        "prep": "em",
        "group": "capitais",
        "pentest": False,
        "region_label": "Capital Mato-Grossense",
        "profile": "agronegócio de grande escala, logística, clínicas, escritórios e empresas comerciais",
        "neighbors": ["campo-grande", "goiania", "brasilia", "porto-velho"],
    },
    {
        "slug": "salvador",
        "name": "Salvador",
        "uf": "BA",
        "state": "Bahia",
        "prep": "em",
        "group": "capitais",
        "pentest": True,
        "region_label": "Capital Baiana",
        "profile": "turismo, serviços corporativos, clínicas de saúde, comércio e empresas de tecnologia",
        "neighbors": ["aracaju", "recife", "fortaleza", "belo-horizonte"],
    },
    {
        "slug": "fortaleza",
        "name": "Fortaleza",
        "uf": "CE",
        "state": "Ceará",
        "prep": "em",
        "group": "capitais",
        "pentest": True,
        "region_label": "Capital Cearense",
        "profile": "hub de conectividade e negócios do Nordeste, comércio, turismo, clínicas e startups",
        "neighbors": ["natal", "recife", "teresina", "salvador"],
    },
    {
        "slug": "recife",
        "name": "Recife",
        "uf": "PE",
        "state": "Pernambuco",
        "prep": "em",
        "group": "capitais",
        "pentest": True,
        "region_label": "Capital Pernambucana",
        "profile": "polo tecnológico (Porto Digital), polo médico do Nordeste, advocacia e comércio forte",
        "neighbors": ["joao-pessoa", "maceio", "natal", "salvador"],
    },
    {
        "slug": "natal",
        "name": "Natal",
        "uf": "RN",
        "state": "Rio Grande do Norte",
        "prep": "em",
        "group": "capitais",
        "pentest": False,
        "region_label": "Capital Potiguar",
        "profile": "turismo, energias renováveis, clínicas, imóveis e comércio de serviços",
        "neighbors": ["joao-pessoa", "fortaleza", "recife", "maceio"],
    },
    {
        "slug": "joao-pessoa",
        "name": "João Pessoa",
        "uf": "PB",
        "state": "Paraíba",
        "prep": "em",
        "group": "capitais",
        "pentest": False,
        "region_label": "Capital Paraibana",
        "profile": "mercado imobiliário em expansão, turismo, clínicas, comércio e profissionais liberais",
        "neighbors": ["recife", "natal", "maceio", "fortaleza"],
    },
    {
        "slug": "maceio",
        "name": "Maceió",
        "uf": "AL",
        "state": "Alagoas",
        "prep": "em",
        "group": "capitais",
        "pentest": False,
        "region_label": "Capital Alagoana",
        "profile": "turismo, hotelaria, clínicas de saúde, comércio local e serviços especializados",
        "neighbors": ["recife", "aracaju", "salvador", "joao-pessoa"],
    },
    {
        "slug": "aracaju",
        "name": "Aracaju",
        "uf": "SE",
        "state": "Sergipe",
        "prep": "em",
        "group": "capitais",
        "pentest": False,
        "region_label": "Capital Sergipana",
        "profile": "setor de energia, comércio regional, clínicas, escritórios e serviços profissionais",
        "neighbors": ["maceio", "salvador", "recife", "fortaleza"],
    },
    {
        "slug": "sao-luis",
        "name": "São Luís",
        "uf": "MA",
        "state": "Maranhão",
        "prep": "em",
        "group": "capitais",
        "pentest": False,
        "region_label": "Capital Maranhense",
        "profile": "logística portuária, comércio, serviços corporativos, saúde e empresas locais",
        "neighbors": ["teresina", "belem", "fortaleza", "palmas"],
    },
    {
        "slug": "teresina",
        "name": "Teresina",
        "uf": "PI",
        "state": "Piauí",
        "prep": "em",
        "group": "capitais",
        "pentest": False,
        "region_label": "Capital Piauiense",
        "profile": "polo médico e educacional do Meio-Norte, comércio regional e prestadores de serviços",
        "neighbors": ["sao-luis", "fortaleza", "recife", "palmas"],
    },
    {
        "slug": "manaus",
        "name": "Manaus",
        "uf": "AM",
        "state": "Amazonas",
        "prep": "em",
        "group": "capitais",
        "pentest": False,
        "region_label": "Capital Amazonense",
        "profile": "Polo Industrial de Manaus, empresas de tecnologia e logística, clínicas e comércio",
        "neighbors": ["belem", "boa-vista", "porto-velho", "rio-branco"],
    },
    {
        "slug": "belem",
        "name": "Belém",
        "uf": "PA",
        "state": "Pará",
        "prep": "em",
        "group": "capitais",
        "pentest": False,
        "region_label": "Capital Paraense",
        "profile": "comércio regional da Amazônia, serviços corporativos, clínicas, advocacia e logística",
        "neighbors": ["macapa", "sao-luis", "manaus", "palmas"],
    },
    {
        "slug": "porto-velho",
        "name": "Porto Velho",
        "uf": "RO",
        "state": "Rondônia",
        "prep": "em",
        "group": "capitais",
        "pentest": False,
        "region_label": "Capital Rondoniense",
        "profile": "agronegócio, energia, logística regional, comércio local e serviços profissionais",
        "neighbors": ["rio-branco", "cuiaba", "manaus", "palmas"],
    },
    {
        "slug": "rio-branco",
        "name": "Rio Branco",
        "uf": "AC",
        "state": "Acre",
        "prep": "em",
        "group": "capitais",
        "pentest": False,
        "region_label": "Capital Acriana",
        "profile": "comércio local, clínicas, escritórios, prestadores de serviços e empreendedores",
        "neighbors": ["porto-velho", "manaus", "cuiaba", "brasilia"],
    },
    {
        "slug": "macapa",
        "name": "Macapá",
        "uf": "AP",
        "state": "Amapá",
        "prep": "em",
        "group": "capitais",
        "pentest": False,
        "region_label": "Capital Amapaense",
        "profile": "comércio de serviços, clínicas, escritórios e empresas em expansão digital",
        "neighbors": ["belem", "manaus", "sao-luis", "boa-vista"],
    },
    {
        "slug": "boa-vista",
        "name": "Boa Vista",
        "uf": "RR",
        "state": "Roraima",
        "prep": "em",
        "group": "capitais",
        "pentest": False,
        "region_label": "Capital Roraimense",
        "profile": "agronegócio, comércio local, clínicas, consultorias e serviços especializados",
        "neighbors": ["manaus", "belem", "macapa", "porto-velho"],
    },
    {
        "slug": "palmas",
        "name": "Palmas",
        "uf": "TO",
        "state": "Tocantins",
        "prep": "em",
        "group": "capitais",
        "pentest": False,
        "region_label": "Capital Tocantinense",
        "profile": "agronegócio, mercado imobiliário, clínicas, escritórios e negócios em crescimento",
        "neighbors": ["goiania", "brasilia", "belem", "teresina"],
    },
]

CITY_BY_SLUG = {c["slug"]: c for c in CITIES}
PENTEST_CITIES = [c for c in CITIES if c.get("pentest")]
PENTEST_SLUGS = {c["slug"] for c in PENTEST_CITIES}


def pick_meta(candidates: List[str], min_len: int, max_len: int, label: str) -> str:
    """Seleciona a primeira variação dentro do intervalo exato de caracteres de CTR."""
    for item in candidates:
        n = len(item)
        if min_len <= n <= max_len:
            return item
    raise ValueError(
        f"Nenhuma variação de {label} ficou entre {min_len}-{max_len} chars: "
        + ", ".join(f"[{len(x)}] {x}" for x in candidates)
    )


def make_site_title(city: Dict) -> str:
    loc = f"{city['prep']} {city['name']}"
    loc_uf = f"{loc}/{city['uf']}"
    return pick_meta(
        [
            f"Programador {loc} | Criação de Sites Profissionais",
            f"Programador {loc_uf} | Criação de Sites & SEO",
            f"Criação de Sites {loc} | Site Profissional & SEO",
            f"Programador {loc} | Sites Profissionais & SEO",
            f"Criação de Sites {loc} | Programador & SEO",
            f"Sites {loc} | Programador Web & SEO",
            f"Programador {loc_uf} | Criação de Sites",
            f"Programador {loc} | Criação de Sites",
            f"Criação de Sites {loc} | SEO & GEO",
            f"Sites {loc_uf} | Código Puro & SEO",
            f"Sites {loc} | Criação e SEO",
        ],
        50,
        60,
        f"site title ({city['slug']})",
    )


def make_site_description(city: Dict) -> str:
    loc = f"{city['prep']} {city['name']}/{city['uf']}"
    return pick_meta(
        [
            f"Criação de sites profissionais {loc} em código puro. Sites rápidos, seguros e otimizados para Google e IAs gerarem novos clientes no WhatsApp.",
            f"Criação de sites {loc} em código puro para empresas e profissionais. Alta velocidade, segurança, SEO e GEO para gerar novos clientes no WhatsApp.",
            f"Desenvolvimento de sites {loc} em código puro. Velocidade máxima, cibersegurança, SEO e GEO para empresas conquistarem novos clientes no WhatsApp.",
            f"Desenvolvimento de sites profissionais {loc} em código puro. Rápidos, seguros e otimizados para Google e IAs gerarem clientes no WhatsApp.",
            f"Sites profissionais {loc} em código puro. Carregamento rápido, segurança, SEO e GEO para sua empresa gerar mais clientes pelo WhatsApp.",
            f"Criação de sites {loc} em código puro. Carregamento rápido, segurança, SEO e GEO para sua empresa atrair clientes no WhatsApp.",
            f"Criação de sites {loc} em código puro: sites rápidos, seguros e otimizados para Google e IAs gerarem contatos no WhatsApp.",
            f"Sites profissionais {loc} em código puro, rápidos e seguros, com SEO e GEO para gerar clientes no WhatsApp.",
        ],
        140,
        158,
        f"site description ({city['slug']})",
    )


def make_pentest_title(city: Dict) -> str:
    loc = f"{city['prep']} {city['name']}"
    loc_uf = f"{loc}/{city['uf']}"
    return pick_meta(
        [
            f"Pentest {loc} | Auditoria de Segurança de Sites OWASP",
            f"Pentest {loc_uf} | Segurança de Sites & Web OWASP",
            f"Pentest Web {loc} | Auditoria de Segurança de Sites",
            f"Pentest {loc} | Segurança de Sites e Sistemas Web",
            f"Pentest Web {loc} | Segurança de Sites OWASP",
            f"Pentest {loc} | Auditoria de Segurança Web",
            f"Pentest {loc} | Segurança Web OWASP",
        ],
        50,
        60,
        f"pentest title ({city['slug']})",
    )


def make_pentest_description(city: Dict) -> str:
    loc = f"{city['prep']} {city['name']}/{city['uf']}"
    return pick_meta(
        [
            f"Pentest de sites, WordPress e sistemas web {loc} com padrão OWASP Top 10. Relatório executivo e técnico, orientação de correção e reteste seguro.",
            f"Pentest web ético {loc} para sites, WordPress, lojas e sistemas seguindo OWASP Top 10. Relatório técnico, orientação de correção e reteste incluso.",
            f"Pentest de sites e sistemas web {loc} baseado no OWASP Top 10. Relatório executivo e técnico, plano de correção e reteste com orçamento gratuito.",
            f"Auditoria e Pentest de sites {loc} com metodologia OWASP Top 10. Relatório executivo e técnico, orientação de correção e reteste. Peça orçamento.",
            f"Pentest web {loc} para sites, WordPress e sistemas com OWASP Top 10. Relatório executivo e técnico, plano de correção e reteste sob consulta.",
            f"Pentest {loc} para sites, WordPress e sistemas (OWASP Top 10). Relatório técnico, orientação de correção e reteste. Orçamento gratuito.",
        ],
        140,
        158,
        f"pentest description ({city['slug']})",
    )


COMMON_CSS = """
        :root {
            --bg-body: #F8FAFC;
            --bg-surface: #FFFFFF;
            --text-primary: #0F172A;
            --text-secondary: #475569;
            --text-light: #94A3B8;
            --primary: #2563EB;
            --primary-dark: #1E40AF;
            --cta-color: #16A34A;
            --cta-hover: #15803D;
            --border-color: #E2E8F0;
            --container-width: 1100px;
            --shadow-sm: 0 1px 2px 0 rgb(0 0 0 / 0.05);
            --shadow-md: 0 4px 6px -1px rgb(0 0 0 / 0.1), 0 2px 4px -2px rgb(0 0 0 / 0.1);
            --shadow-lg: 0 20px 25px -5px rgb(0 0 0 / 0.1);
            --shadow-xl: 0 25px 50px -12px rgba(15, 23, 42, 0.25);
        }
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { font-family: 'Inter', sans-serif; background-color: var(--bg-body); color: var(--text-primary); line-height: 1.6; overflow-x: hidden; scroll-behavior: smooth; }
        h1, h2, h3, h4 { font-weight: 700; line-height: 1.24; letter-spacing: -0.02em; }
        h1 { font-size: clamp(1.95rem, 4.8vw, 3.15rem); }
        h2 { font-size: clamp(1.65rem, 3.8vw, 2.3rem); }
        h3 { font-size: clamp(1.16rem, 2.4vw, 1.4rem); }
        p { color: var(--text-secondary); }
        .container { width: 100%; max-width: var(--container-width); margin: 0 auto; padding: 0 20px; }
        section { padding: 70px 0; }
        header { padding: 16px 0; border-bottom: 1px solid var(--border-color); position: sticky; top: 0; background: rgba(255,255,255,0.96); backdrop-filter: blur(10px); z-index: 100; }
        .header-content { display: flex; align-items: center; justify-content: space-between; gap: 16px; }
        .logo { font-weight: 800; font-size: 1.45rem; color: var(--text-primary); text-decoration: none; white-space: nowrap; }
        .logo span { color: var(--primary); }
        .nav-links { display: none; list-style: none; align-items: center; gap: 24px; }
        .nav-link { color: var(--text-secondary); text-decoration: none; font-weight: 500; font-size: 0.95rem; transition: color 0.2s; }
        .nav-link:hover, .nav-link.active { color: var(--primary); font-weight: 600; }
        .nav-btn { background: var(--cta-color); color: #FFFFFF; padding: 10px 18px; border-radius: 8px; text-decoration: none; font-weight: 600; font-size: 0.9rem; }
        .nav-btn:hover { background: var(--cta-hover); }
        .menu-toggle { display: inline-flex; align-items: center; justify-content: center; width: 42px; height: 42px; border-radius: 8px; border: 1px solid var(--border-color); background: #FFFFFF; color: var(--text-primary); cursor: pointer; }
        .mobile-menu { display: none; flex-direction: column; gap: 12px; padding: 16px 20px 20px; background: #FFFFFF; border-top: 1px solid var(--border-color); }
        .mobile-menu.open { display: flex; }
        .mobile-menu a { text-decoration: none; color: var(--text-primary); font-weight: 500; padding: 8px 0; }
        .mobile-menu .nav-btn { text-align: center; color: #FFFFFF; }
        @media(min-width: 820px) { .nav-links { display: flex; } .menu-toggle { display: none; } .mobile-menu { display: none !important; } }
        .breadcrumb { padding: 18px 0 0; font-size: 0.88rem; color: var(--text-secondary); display: flex; align-items: center; gap: 8px; flex-wrap: wrap; }
        .breadcrumb a { color: var(--primary); text-decoration: none; font-weight: 500; }
        .breadcrumb a:hover { text-decoration: underline; }
        .btn { display: inline-flex; align-items: center; justify-content: center; padding: 15px 28px; font-weight: 600; text-decoration: none; border-radius: 8px; transition: all 0.25s ease; text-align: center; cursor: pointer; font-size: 1rem; }
        .btn-primary { background-color: var(--primary); color: #FFFFFF; box-shadow: 0 4px 14px 0 rgba(37, 99, 235, 0.3); }
        .btn-primary:hover { background-color: var(--primary-dark); transform: translateY(-2px); }
        .btn-cta { background-color: var(--cta-color); color: #FFFFFF; box-shadow: 0 10px 15px -3px rgba(22, 163, 74, 0.3); width: 100%; }
        @media(min-width: 768px) { .btn-cta { width: auto; } }
        .btn-cta:hover { background-color: var(--cta-hover); transform: translateY(-2px); }
        .btn-outline { background: #FFFFFF; color: var(--text-primary); border: 1.5px solid var(--border-color); }
        .btn-outline:hover { border-color: var(--primary); color: var(--primary); background: #EFF6FF; }
        .hero { padding: 48px 0 60px; background: radial-gradient(circle at top right, #DBEAFE 0%, transparent 40%); }
        .hero-badge { background: #EFF6FF; color: var(--primary); padding: 7px 16px; border-radius: 50px; font-size: 0.84rem; font-weight: 600; text-transform: uppercase; border: 1px solid #BFDBFE; display: inline-block; margin-bottom: 20px; letter-spacing: 0.04em; }
        .hero-badge-dark { background: #0F172A; color: #93C5FD; border-color: #1E3A8A; }
        .hero-actions { display: flex; flex-direction: column; gap: 14px; justify-content: center; align-items: center; }
        @media(min-width: 768px) { .hero-actions { flex-direction: row; } }
        .grid-2 { display: grid; grid-template-columns: 1fr; gap: 36px; align-items: center; }
        @media(min-width: 900px) { .grid-2 { grid-template-columns: 1fr 1fr; } }
        .grid-3 { display: grid; grid-template-columns: repeat(auto-fit, minmax(270px, 1fr)); gap: 26px; }
        .grid-4 { display: grid; grid-template-columns: repeat(auto-fit, minmax(230px, 1fr)); gap: 22px; }
        .card { background: var(--bg-surface); padding: 30px; border-radius: 12px; border: 1px solid var(--border-color); transition: all 0.25s ease; }
        .card:hover { transform: translateY(-4px); box-shadow: var(--shadow-md); }
        .icon-box { width: 50px; height: 50px; background: #EFF6FF; color: var(--primary); border-radius: 12px; display: flex; align-items: center; justify-content: center; font-size: 1.5rem; margin-bottom: 16px; }
        .timeline { max-width: 820px; margin: 0 auto; }
        .timeline-item { display: flex; gap: 20px; margin-bottom: 28px; }
        .timeline-number { width: 46px; height: 46px; background: var(--primary); color: #FFFFFF; border-radius: 50%; display: flex; align-items: center; justify-content: center; font-weight: 700; flex-shrink: 0; }
        .expert-photo { width: 100%; max-width: 430px; margin: 0 auto; border-radius: 14px; overflow: hidden; box-shadow: var(--shadow-lg); position: relative; background: #1E293B; }
        .expert-photo img { width: 100%; height: auto; display: block; object-fit: cover; }
        .expert-label { position: absolute; bottom: 20px; left: 20px; background: var(--primary); color: #FFFFFF; padding: 10px 18px; font-weight: 700; border-radius: 8px; font-size: 0.9rem; }
        .pricing-container { max-width: 780px; margin: 0 auto; }
        .pricing-box-single { background: #0F172A; color: #FFFFFF; border-radius: 20px; padding: 44px 30px; border: 2px solid var(--primary); box-shadow: var(--shadow-xl); display: flex; flex-direction: column; }
        @media(min-width: 768px) { .pricing-box-single { padding: 50px 46px; } }
        .pricing-badge { background: var(--primary); color: #FFFFFF; padding: 7px 18px; border-radius: 30px; font-size: 0.84rem; font-weight: 700; text-transform: uppercase; align-self: center; margin-bottom: 20px; }
        .price-highlight-area { text-align: center; border-bottom: 1px solid #1E293B; padding-bottom: 26px; margin-bottom: 26px; }
        .price-amount { font-size: clamp(2.5rem, 6vw, 3.35rem); font-weight: 800; line-height: 1; margin-bottom: 8px; }
        .maintenance-callout { background: #1E293B; border: 1px solid #334155; border-radius: 12px; padding: 16px 20px; margin: 18px auto 0; max-width: 520px; }
        .check-list { list-style: none; text-align: left; }
        .check-list li { margin-bottom: 12px; display: flex; align-items: flex-start; gap: 11px; }
        .check-list svg { color: #4ADE80; width: 20px; flex-shrink: 0; margin-top: 3px; }
        .check-list-dark li { color: #E2E8F0; }
        .cross-box { margin-top: 26px; background: #FFFFFF; border: 1.5px solid var(--border-color); border-left: 5px solid var(--primary); border-radius: 12px; padding: 22px 26px; display: flex; flex-direction: column; gap: 14px; align-items: flex-start; justify-content: space-between; }
        @media(min-width: 720px) { .cross-box { flex-direction: row; align-items: center; } }
        .neighbor-links { display: flex; flex-wrap: wrap; justify-content: center; gap: 10px; }
        .neighbor-pill { padding: 9px 16px; background: #FFFFFF; border: 1px solid var(--border-color); border-radius: 999px; text-decoration: none; color: var(--text-primary); font-size: 0.9rem; font-weight: 500; transition: all 0.2s; }
        .neighbor-pill:hover { border-color: var(--primary); color: var(--primary); background: #EFF6FF; }
        .faq-item { background: #FFFFFF; border: 1px solid var(--border-color); border-radius: 8px; margin-bottom: 14px; overflow: hidden; }
        .faq-question { width: 100%; padding: 18px 22px; background: transparent; border: none; text-align: left; font-weight: 600; font-size: 1rem; color: var(--text-primary); cursor: pointer; display: flex; justify-content: space-between; align-items: center; }
        .faq-question:hover { background: #F8FAFC; }
        .faq-answer { max-height: 0; overflow: hidden; transition: max-height 0.3s ease-out; padding: 0 22px; }
        .faq-answer.active { padding-bottom: 18px; }
        .faq-icon { transition: transform 0.3s; font-size: 1.2rem; color: var(--primary); font-weight: 700; }
        .faq-question.active .faq-icon { transform: rotate(45deg); }
        footer { padding: 48px 0 36px; background: #FFFFFF; border-top: 1px solid var(--border-color); text-align: center; }
        .footer-nav { display: flex; flex-wrap: wrap; justify-content: center; gap: 10px 18px; margin-bottom: 20px; font-size: 0.9rem; }
        .footer-nav a { color: var(--primary); text-decoration: none; font-weight: 500; }
        .footer-nav a:hover { text-decoration: underline; }
        .floating-whatsapp { position: fixed; bottom: 24px; right: 24px; background: #25D366; color: #FFFFFF; width: 60px; height: 60px; border-radius: 50%; display: flex; align-items: center; justify-content: center; box-shadow: 0 8px 16px rgba(0,0,0,0.2); z-index: 1000; text-decoration: none; }
        .floating-whatsapp:hover { transform: scale(1.08); }
        .text-center { text-align: center; }
        .mb-1 { margin-bottom: 8px; }
        .mb-2 { margin-bottom: 16px; }
        .mb-3 { margin-bottom: 24px; }
        .mb-4 { margin-bottom: 32px; }
        .mb-5 { margin-bottom: 40px; }
"""

COMMON_JS = """
    <script>
        function toggleFAQ(button) {
            const answer = button.nextElementSibling;
            const isAlreadyOpen = button.classList.contains('active');
            document.querySelectorAll('.faq-question').forEach(btn => {
                btn.classList.remove('active');
                if (btn.nextElementSibling) {
                    btn.nextElementSibling.classList.remove('active');
                    btn.nextElementSibling.style.maxHeight = null;
                }
            });
            if (!isAlreadyOpen) {
                button.classList.add('active');
                answer.classList.add('active');
                answer.style.maxHeight = (answer.scrollHeight + 40) + "px";
            }
        }
        (function () {
            const toggle = document.getElementById('menuToggle');
            const menu = document.getElementById('mobileMenu');
            if (!toggle || !menu) return;
            toggle.addEventListener('click', function () {
                const isOpen = menu.classList.toggle('open');
                toggle.setAttribute('aria-expanded', String(isOpen));
            });
        })();
    </script>
"""

HEADER_HTML = """    <header>
        <div class="container header-content">
            <a href="/" class="logo" aria-label="Site Profissional - Página Inicial">Site<span>Profissional</span></a>
            <nav aria-label="Navegação principal">
                <ul class="nav-links">
                    <li><a href="/" class="nav-link">Início</a></li>
                    <li><a href="/criacao-de-sites/" class="nav-link{sites_active}">Criação de Sites</a></li>
                    <li><a href="/pentest/" class="nav-link{pentest_active}">Pentest</a></li>
                    <li><a href="/#sobre" class="nav-link">Sobre</a></li>
                    <li><a href="{whatsapp_url}" class="nav-btn" target="_blank" rel="noopener noreferrer">WhatsApp Direto</a></li>
                </ul>
            </nav>
            <button class="menu-toggle" id="menuToggle" type="button" aria-label="Abrir menu de navegação" aria-expanded="false" aria-controls="mobileMenu">
                <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><line x1="3" y1="6" x2="21" y2="6"/><line x1="3" y1="12" x2="21" y2="12"/><line x1="3" y1="18" x2="21" y2="18"/></svg>
            </button>
        </div>
        <div class="mobile-menu" id="mobileMenu">
            <a href="/">Início</a>
            <a href="/criacao-de-sites/">Criação de Sites</a>
            <a href="/pentest/">Pentest &amp; Segurança</a>
            <a href="/#sobre">Sobre o Victor</a>
            <a href="{whatsapp_url}" class="nav-btn" target="_blank" rel="noopener noreferrer">Falar no WhatsApp</a>
        </div>
    </header>"""

CHECK_SVG = '<svg viewBox="0 0 20 20" fill="currentColor"><path fill-rule="evenodd" d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z" clip-rule="evenodd"/></svg>'

WHATSAPP_FLOAT_HTML = """    <a href="{whatsapp_url}" class="floating-whatsapp" target="_blank" rel="noopener noreferrer" aria-label="Falar no WhatsApp com o desenvolvedor Victor">
        <svg fill="currentColor" viewBox="0 0 24 24" style="width: 30px; height: 30px;">
            <path d="M.057 24l1.687-6.163c-1.041-1.804-1.588-3.849-1.587-5.946.003-6.556 5.338-11.891 11.893-11.891 3.181.001 6.167 1.24 8.413 3.488 2.245 2.248 3.481 5.236 3.48 8.414-.003 6.557-5.338 11.892-11.893 11.892-1.99-.001-3.951-.5-5.688-1.448l-6.305 1.654zm6.597-3.807c1.676.995 3.276 1.591 5.392 1.592 5.448 0 9.886-4.434 9.889-9.885.002-5.462-4.415-9.89-9.881-9.892-5.452 0-9.887 4.434-9.889 9.884-.001 2.225.651 3.891 1.746 5.634l-.999 3.648 3.742-.981zm11.387-5.464c-.074-.124-.272-.198-.57-.347-.297-.149-1.758-.868-2.031-.967-.272-.099-.47-.149-.669.149-.198.297-.768.967-.941 1.165-.173.198-.347.223-.644.074-.297-.149-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.297-.347.446-.521.151-.172.2-.296.3-.495.099-.198.05-.372-.025-.521-.075-.148-.669-1.611-.916-2.206-.242-.579-.487-.501-.669-.51l-.57-.01c-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.095 3.2 5.076 4.487.709.306 1.263.489 1.694.626.712.226 1.36.194 1.872.118.571-.085 1.758-.719 2.006-1.413.248-.695.248-1.29.173-1.414z"/>
        </svg>
    </a>"""


def build_programador_city_page(city: Dict) -> str:
    """Gera a landing page local de Criação de Sites / Programador para uma cidade."""
    name = city["name"]
    uf = city["uf"]
    state = city["state"]
    prep = city["prep"]
    loc = f"{prep} {name}"
    loc_uf = f"{loc}/{uf}"
    canonical = f"{DOMAIN}/programador/{city['slug']}/"
    title = make_site_title(city)
    description = make_site_description(city)
    whatsapp_url = make_whatsapp_url(
        f"Oi Victor, vim pela página de Criação de Sites {loc_uf} (siteprofissional.pro) e quero ter um site profissional para minha empresa."
    )
    is_hq = city.get("is_hq", False)
    pentest_href = f"/pentest/{city['slug']}/" if city["slug"] in PENTEST_SLUGS else "/pentest/"
    pentest_cta_label = (
        f"Ver Pentest {loc}" if city["slug"] in PENTEST_SLUGS else "Conhecer Serviço de Pentest"
    )

    geo_tags = ""
    if is_hq:
        geo_tags = """    <!-- Dados geográficos verificados da sede oficial -->
    <meta name="geo.region" content="BR-SP">
    <meta name="geo.placename" content="Ourinhos">
    <meta name="geo.position" content="-22.9788;-49.8705">
    <meta name="ICBM" content="-22.9788, -49.8705">
"""

    service_node: Dict = {
        "@type": "ProfessionalService",
        "@id": f"{canonical}#service",
        "name": f"Site Profissional - Programador {loc}",
        "description": f"Criação de sites profissionais, landing pages e SEO/GEO {loc_uf} para empresas e profissionais liberais.",
        "image": f"{DOMAIN}/assets/images/foto-victor-siteprofissional.png",
        "url": canonical,
        "telephone": "+5514997715865",
        "priceRange": "A partir de R$1000",
        "address": {
            "@type": "PostalAddress",
            "addressLocality": "Ourinhos",
            "addressRegion": "SP",
            "addressCountry": "BR",
        },
        "areaServed": [
            {"@type": "City", "name": name},
            {"@type": "State", "name": state},
        ],
        "founder": {"@id": f"{DOMAIN}/#victor"},
        "hasOfferCatalog": {
            "@type": "OfferCatalog",
            "name": f"Serviços de Criação de Sites {loc}",
            "itemListElement": [
                {
                    "@type": "Offer",
                    "itemOffered": {
                        "@type": "Service",
                        "name": f"Criação de Sites Institucionais {loc}",
                        "description": f"Desenvolvimento sob medida em código puro para empresas {loc_uf}.",
                    },
                },
                {
                    "@type": "Offer",
                    "itemOffered": {
                        "@type": "Service",
                        "name": f"Landing Pages de Alta Conversão {loc}",
                        "description": "Páginas otimizadas para anúncios e geração de contatos no WhatsApp.",
                    },
                },
                {
                    "@type": "Offer",
                    "itemOffered": {
                        "@type": "Service",
                        "name": f"SEO Local e GEO para Empresas {loc}",
                        "description": "Estruturação semântica para Google, ChatGPT, Gemini e Perplexity.",
                    },
                },
            ],
        },
    }
    if is_hq:
        service_node["geo"] = {
            "@type": "GeoCoordinates",
            "latitude": -22.9788,
            "longitude": -49.8705,
        }

    faq_items = [
        (
            f"Quanto custa criar um site {loc}?",
            f"O desenvolvimento completo sob medida {loc_uf} começa a partir de R$ 1.000 (valor único de criação) + R$ 100/mês, que cobre hospedagem de alta velocidade, manutenção técnica e suporte direto com o programador Victor para atualizações de textos, fotos e contatos.",
        ),
        (
            f"Como funciona o atendimento para empresas {loc}?",
            f"O atendimento para negócios {loc_uf} ({city['region_label']}) é 100% direto com o desenvolvedor Victor via WhatsApp, telefone e videochamada — sem burocracia nem intermediários, garantindo entrega ágil.",
        ),
        (
            "Quanto tempo leva para o site ficar pronto?",
            "Em média até 7 dias úteis após o recebimento das informações e materiais do seu negócio. Como o site é programado em código puro, o processo é enxuto, rápido e sem travamentos.",
        ),
        (
            f"Um site profissional ajuda minha empresa a aparecer no Google e nas IAs {loc}?",
            f"Sim. Aplicamos SEO local e GEO com marcação Schema.org indicando explicitamente seus serviços e atuação {loc_uf}, ajudando Google, ChatGPT, Gemini, Grok e Perplexity a recomendarem sua empresa.",
        ),
        (
            "O domínio fica no meu nome e o site funciona no celular?",
            "Sim. O domínio (ex: suaempresa.com.br) é registrado no seu próprio CPF ou CNPJ e o site nasce 100% Mobile First, carregando em menos de 1 segundo mesmo no 4G.",
        ),
        (
            f"Vocês também fazem Pentest em sites que já existem {loc}?",
            f"Sim. Para empresas {loc_uf} que já possuem site, WordPress, loja ou sistema web, oferecemos Pentest ético baseado no OWASP Top 10 com relatório executivo e técnico, plano de correção e reteste.",
        ),
    ]

    schema = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "WebSite",
                "@id": f"{DOMAIN}/#website",
                "url": f"{DOMAIN}/",
                "name": "Site Profissional",
            },
            {
                "@type": "WebPage",
                "@id": f"{canonical}#webpage",
                "url": canonical,
                "name": title,
                "description": description,
                "isPartOf": {"@id": f"{DOMAIN}/#website"},
                "breadcrumb": {"@id": f"{canonical}#breadcrumb"},
                "dateModified": DATE_MODIFIED,
                "inLanguage": "pt-BR",
            },
            {
                "@type": "BreadcrumbList",
                "@id": f"{canonical}#breadcrumb",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Início", "item": f"{DOMAIN}/"},
                    {"@type": "ListItem", "position": 2, "name": "Programador", "item": f"{DOMAIN}/programador/"},
                    {"@type": "ListItem", "position": 3, "name": f"{name}/{uf}", "item": canonical},
                ],
            },
            {
                "@type": "Person",
                "@id": f"{DOMAIN}/#victor",
                "name": "Victor",
                "jobTitle": "Desenvolvedor Web e Especialista em Cibersegurança",
                "image": f"{DOMAIN}/assets/images/foto-victor-siteprofissional.png",
            },
            service_node,
            {
                "@type": "FAQPage",
                "@id": f"{canonical}#faq",
                "mainEntity": [
                    {
                        "@type": "Question",
                        "name": q,
                        "acceptedAnswer": {"@type": "Answer", "text": a},
                    }
                    for q, a in faq_items
                ],
            },
        ],
    }

    neighbors_html = "\n".join(
        f'                    <a href="/programador/{nb}/" class="neighbor-pill">Criação de Sites {CITY_BY_SLUG[nb]["prep"]} {CITY_BY_SLUG[nb]["name"]}/{CITY_BY_SLUG[nb]["uf"]}</a>'
        for nb in city["neighbors"]
        if nb in CITY_BY_SLUG
    )

    faq_html = "\n".join(
        f"""                    <div class="faq-item">
                        <button type="button" class="faq-question" onclick="toggleFAQ(this)">
                            <span>{q}</span>
                            <span class="faq-icon">+</span>
                        </button>
                        <div class="faq-answer">
                            <p>{a}</p>
                        </div>
                    </div>"""
        for q, a in faq_items
    )

    badge_text = (
        f"Sede Oficial • Atendimento em {name}/{uf} e Região"
        if is_hq
        else f"Atendimento Online Especializado {loc_uf} • {city['region_label']}"
    )

    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">

    <title>{title}</title>
    <meta name="description" content="{description}">
    <link rel="canonical" href="{canonical}">
    <meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large, max-video-preview:-1">

{geo_tags}    <!-- Open Graph -->
    <meta property="og:type" content="website">
    <meta property="og:locale" content="pt_BR">
    <meta property="og:url" content="{canonical}">
    <meta property="og:title" content="{title}">
    <meta property="og:description" content="{description}">
    <meta property="og:site_name" content="Site Profissional">
    <meta property="og:image" content="{DOMAIN}/assets/images/foto-victor-siteprofissional.png">
    <meta property="og:image:alt" content="Victor - Programador Web e Criação de Sites {loc_uf}">

    <!-- Twitter Card -->
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:title" content="{title}">
    <meta name="twitter:description" content="{description}">
    <meta name="twitter:image" content="{DOMAIN}/assets/images/foto-victor-siteprofissional.png">

    <!-- Dados Estruturados Schema.org -->
    <script type="application/ld+json">
{json.dumps(schema, ensure_ascii=False, indent=2)}
    </script>

    <!-- Google Analytics 4 -->
    <script async src="https://www.googletagmanager.com/gtag/js?id={GA_ID}"></script>
    <script>
      window.dataLayer = window.dataLayer || [];
      function gtag(){{dataLayer.push(arguments);}}
      gtag('js', new Date());
      gtag('config', '{GA_ID}');
    </script>

    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">

    <style>{COMMON_CSS}    </style>
</head>
<body>

{HEADER_HTML.format(sites_active=" active", pentest_active="", whatsapp_url=whatsapp_url)}

    <main>
        <div class="container">
            <nav class="breadcrumb" aria-label="Migalha de pão">
                <a href="/">Início</a>
                <span>/</span>
                <a href="/programador/">Programador</a>
                <span>/</span>
                <span style="color: var(--text-primary); font-weight: 500;">{name}/{uf}</span>
            </nav>
        </div>

        <!-- HERO LOCAL -->
        <section class="hero">
            <div class="container">
                <div style="max-width: 860px; margin: 0 auto; text-align: center;">
                    <span class="hero-badge">{badge_text}</span>
                    <h1 class="mb-3">
                        Programador {loc} para <span style="color: var(--primary);">criação de sites</span> profissionais
                    </h1>
                    <p style="font-size: 1.16rem; margin-bottom: 34px; max-width: 770px; margin-left: auto; margin-right: auto;">
                        Desenvolvimento web sob medida em código puro para {city['profile']} {loc_uf}. Sites ultrarrápidos, seguros e estruturados para o Google e as Inteligências Artificiais indicarem sua empresa e gerarem novos clientes no WhatsApp.
                    </p>
                    <div class="hero-actions">
                        <a href="{whatsapp_url}" class="btn btn-cta" target="_blank" rel="noopener noreferrer" style="padding: 18px 34px;">
                            Solicitar Orçamento no WhatsApp
                        </a>
                        <a href="/criacao-de-sites/" class="btn btn-outline" style="padding: 17px 26px;">
                            Ver Comparativo e Detalhes
                        </a>
                    </div>
                    <p style="font-size: 0.92rem; margin-top: 18px;">
                        <span style="color: var(--cta-color); font-weight: 700;">●</span> Atendimento direto com o programador Victor • Sem intermediários • Entrega média em 7 dias úteis
                    </p>
                </div>
            </div>
        </section>

        <!-- PARA QUEM É NA CIDADE -->
        <section style="background: #FFFFFF; border-top: 1px solid var(--border-color); border-bottom: 1px solid var(--border-color);">
            <div class="container">
                <div class="text-center mb-5">
                    <h2 class="mb-2">Criação de sites para empresas e profissionais {loc_uf}</h2>
                    <p style="max-width: 720px; margin: 0 auto;">Soluções digitais sob medida para o perfil econômico de {name} ({city['region_label']}): {city['profile']}.</p>
                </div>
                <div class="grid-4">
                    <article class="card">
                        <div class="icon-box">🏥</div>
                        <h3 class="mb-2">Clínicas e Saúde</h3>
                        <p>Médicos, dentistas, psicólogos, nutricionistas e clínicas {loc} que buscam autoridade e agendamentos diretos no WhatsApp.</p>
                    </article>
                    <article class="card">
                        <div class="icon-box">⚖️</div>
                        <h3 class="mb-2">Serviços Especializados</h3>
                        <p>Advogados, contadores, engenheiros, corretores e consultorias que precisam de presença institucional sólida {loc_uf}.</p>
                    </article>
                    <article class="card">
                        <div class="icon-box">🏢</div>
                        <h3 class="mb-2">Empresas e Comércio</h3>
                        <p>Lojas, indústrias, distribuidoras e negócios locais de {name} que querem ser encontrados por quem já está pronto para comprar.</p>
                    </article>
                    <article class="card">
                        <div class="icon-box">🎯</div>
                        <h3 class="mb-2">Landing Pages &amp; Anúncios</h3>
                        <p>Páginas rápidas voltadas para campanhas no Google Ads e redes sociais com alta taxa de conversão {loc}.</p>
                    </article>
                </div>
            </div>
        </section>

        <!-- DIFERENCIAIS DE BUSCA LOCAL E GEO -->
        <section>
            <div class="container">
                <div class="text-center mb-5">
                    <h2 class="mb-2">Como um site profissional gera clientes {loc}</h2>
                    <p style="max-width: 700px; margin: 0 auto;">Antes de contratar um serviço ou visitar uma empresa {loc_uf}, seu cliente pesquisa no Google e nas IAs.</p>
                </div>
                <div class="grid-3">
                    <article class="card">
                        <div class="icon-box">📍</div>
                        <h3 class="mb-2">Destaque no Google e Buscas Locais</h3>
                        <p>Quando clientes pesquisam no Google pelo nome da sua empresa ou pelos serviços e produtos que você oferece {loc}, seu site estruturado aparece em destaque para quem tem intenção real de contratar.</p>
                    </article>
                    <article class="card">
                        <div class="icon-box">🤖</div>
                        <h3 class="mb-2">Recomendado por Mecanismos de IA</h3>
                        <p>Hoje as pessoas pesquisam serviços diretamente no ChatGPT, Gemini, Grok e Perplexity. Trabalhamos com dados estruturados e tecnologias GEO para fazer as IAs indicarem a sua empresa {loc}.</p>
                    </article>
                    <article class="card">
                        <div class="icon-box">🏛️</div>
                        <h3 class="mb-2">Toda Empresa Precisa de um Site Oficial</h3>
                        <p>Toda empresa séria precisa de um site próprio. Redes sociais mudam algoritmos sem aviso, enquanto seu endereço oficial (.com.br) transmite respaldo e segurança para fechar contratos {loc}.</p>
                    </article>
                    <article class="card">
                        <div class="icon-box">⚡</div>
                        <h3 class="mb-2">Código Puro, Velocidade e Cibersegurança</h3>
                        <p>Desenvolvido em HTML, CSS e JavaScript puros com técnicas de engenharia de software e cibersegurança. Sem plugins vulneráveis, abre em menos de 1 segundo no 4G e mantém sua marca protegida.</p>
                    </article>
                    <article class="card">
                        <div class="icon-box">💬</div>
                        <h3 class="mb-2">Direcionamento Direto ao WhatsApp</h3>
                        <p>Toda a página é planejada para quebrar objeções, apresentar seus diferenciais com clareza e levar o visitante a iniciar uma conversa no seu WhatsApp em um clique.</p>
                    </article>
                    <article class="card">
                        <div class="icon-box">🛡️</div>
                        <h3 class="mb-2">Suporte Direto e Estabilidade 24/7</h3>
                        <p>Hospedagem de alta velocidade e atendimento direto com o programador Victor para ajustes de textos, telefones e fotos sem filas ou chamados lentos.</p>
                    </article>
                </div>
            </div>
        </section>

        <!-- SOBRE O VICTOR -->
        <section id="sobre" style="background: #FFFFFF; border-top: 1px solid var(--border-color); border-bottom: 1px solid var(--border-color);">
            <div class="container">
                <div class="grid-2">
                    <div>
                        <div class="expert-photo">
                            <picture>
                                <source srcset="/assets/images/foto-victor-siteprofissional.webp" type="image/webp">
                                <img src="/assets/images/foto-victor-siteprofissional.png" alt="Victor - Programador Web atendendo {name}/{uf}" width="720" height="720" loading="lazy" decoding="async">
                            </picture>
                            <div class="expert-label">Victor • Programador &amp; Cibersegurança</div>
                        </div>
                    </div>
                    <div>
                        <h2 class="mb-3">Quem desenvolve seu site {loc}</h2>
                        <p class="mb-2">Sou <strong>Victor</strong>, programador web com sede em Ourinhos/SP e atendimento online em todo o Brasil, incluindo empresas e profissionais {loc_uf}. Já desenvolvi mais de 100 projetos digitais com foco em velocidade, segurança e geração de vendas.</p>
                        <p class="mb-4">Seu projeto é escrito pessoalmente em código puro — nunca terceirizado para templates prontos e pesados.</p>
                        <div style="background: #F8FAFC; padding: 22px; border-radius: 12px; border: 1px solid var(--border-color);">
                            <h3 style="margin-bottom: 14px; color: var(--primary); font-size: 1.05rem;">Formação Técnica:</h3>
                            <ul class="check-list">
                                <li>{CHECK_SVG}<span><strong>Certificado Google</strong> em TI e Cibersegurança</span></li>
                                <li>{CHECK_SVG}<span><strong>Análise e Desenvolvimento de Sistemas</strong></span></li>
                                <li>{CHECK_SVG}<span><strong>Cibersegurança</strong></span></li>
                                <li>{CHECK_SVG}<span><strong>Engenharia de Software</strong> (Cursando)</span></li>
                            </ul>
                        </div>
                    </div>
                </div>
            </div>
        </section>

        <!-- INVESTIMENTO + CHAMADA PENTEST -->
        <section id="investimento" style="background: #F1F5F9;">
            <div class="container">
                <div class="text-center mb-5">
                    <h2 class="mb-2">Investimento Transparente {loc_uf}</h2>
                    <p style="max-width: 620px; margin: 0 auto;">Solução completa para colocar sua empresa no ar com máxima performance.</p>
                </div>
                <div class="pricing-container">
                    <div class="pricing-box-single">
                        <span class="pricing-badge">✨ Solução Completa sob Medida</span>
                        <div class="price-highlight-area">
                            <h3 style="font-size: 1.75rem; margin-bottom: 10px; color: #FFFFFF;">Site Profissional de Alta Performance</h3>
                            <p style="color: #94A3B8; max-width: 560px; margin: 0 auto 18px;">Criação personalizada para atrair clientes {loc}, carregar em menos de 1 segundo e converter contatos no WhatsApp.</p>
                            <div style="font-size: 1.05rem; color: #94A3B8;">A partir de</div>
                            <div class="price-amount">R$ 1.000</div>
                            <p style="color: #CBD5E1; font-size: 0.92rem; margin: 0;">Valor único de desenvolvimento</p>
                            <div class="maintenance-callout">
                                <div style="font-size: 1.3rem; font-weight: 800; color: #4ADE80; margin-bottom: 4px;">+ R$ 100/mês</div>
                                <p style="font-size: 0.9rem; color: #E2E8F0; margin: 0;">Hospedagem de Alta Velocidade + Manutenção Técnica + Suporte Direto</p>
                            </div>
                        </div>
                        <ul class="check-list check-list-dark" style="margin-bottom: 30px;">
                            <li>{CHECK_SVG}<span><strong>Código puro e ultrarrápido:</strong> sem lentidão nem plugins vulneráveis.</span></li>
                            <li>{CHECK_SVG}<span><strong>SEO Local &amp; GEO:</strong> otimizado para buscas {loc_uf} no Google e nas IAs.</span></li>
                            <li>{CHECK_SVG}<span><strong>Mobile First + SSL:</strong> visual perfeito no celular com criptografia HTTPS.</span></li>
                            <li>{CHECK_SVG}<span><strong>Suporte contínuo:</strong> atualizações inclusas (contrato inicial de 12 meses).</span></li>
                        </ul>
                        <a href="{whatsapp_url}" class="btn btn-cta" target="_blank" rel="noopener noreferrer" style="padding: 18px; font-size: 1.1rem;">
                            Quero Meu Site Profissional
                        </a>
                    </div>

                    <div class="cross-box">
                        <div>
                            <strong style="display: block; font-size: 1.05rem; margin-bottom: 4px;">🛡️ Já tem site ou sistema web {loc}?</strong>
                            <p style="font-size: 0.92rem; margin: 0;">Descubra falhas de segurança antes de invasores com nosso serviço de <strong>Pentest Web (OWASP Top 10)</strong>.</p>
                        </div>
                        <a href="{pentest_href}" class="btn btn-primary" style="padding: 12px 20px; white-space: nowrap;">{pentest_cta_label}</a>
                    </div>
                </div>
            </div>
        </section>

        <!-- FAQ LOCAL -->
        <section id="faq">
            <div class="container">
                <div class="text-center mb-5">
                    <h2 class="mb-2">Perguntas Frequentes sobre Criação de Sites {loc}</h2>
                    <p>Respostas diretas para tirar todas as suas dúvidas</p>
                </div>
                <div style="max-width: 820px; margin: 0 auto;">
{faq_html}
                </div>
            </div>
        </section>

        <!-- INTERLINKING REGIONAL -->
        <section style="background: #FFFFFF; border-top: 1px solid var(--border-color); border-bottom: 1px solid var(--border-color); padding: 48px 0;">
            <div class="container text-center">
                <h2 style="font-size: 1.35rem; margin-bottom: 12px;">Outras cidades próximas e polos atendidos</h2>
                <p style="font-size: 0.95rem; margin-bottom: 22px;">Atendimento online para empresas de todo o Brasil:</p>
                <div class="neighbor-links">
{neighbors_html}
                    <a href="/programador/" class="neighbor-pill" style="border-color: var(--primary); color: var(--primary);">Ver todas as cidades &rarr;</a>
                </div>
            </div>
        </section>

        <!-- CTA FINAL -->
        <section style="background: linear-gradient(135deg, var(--primary) 0%, var(--primary-dark) 100%); color: white; text-align: center;">
            <div class="container">
                <h2 style="color: white; margin-bottom: 18px;">Vamos criar o site da sua empresa {loc}?</h2>
                <p style="color: #BFDBFE; max-width: 660px; margin: 0 auto 34px; font-size: 1.12rem;">
                    Destaque sua marca no Google e nas IAs e receba contatos de clientes qualificados diretamente no WhatsApp.
                </p>
                <a href="{whatsapp_url}" class="btn" target="_blank" rel="noopener noreferrer" style="background: var(--cta-color); color: white; padding: 18px 36px; font-size: 1.15rem; box-shadow: 0 10px 20px rgba(0,0,0,0.2);">
                    Falar com Victor no WhatsApp
                </a>
            </div>
        </section>
    </main>

    <footer>
        <div class="container">
            <div style="font-weight: 800; font-size: 1.4rem; margin-bottom: 12px;">
                <a href="/" style="text-decoration: none; color: var(--text-primary);">Site<span style="color: var(--primary);">Profissional</span></a>
            </div>
            <p style="font-size: 0.9rem; max-width: 540px; margin: 0 auto 20px;">
                Criação de sites profissionais, SEO, GEO e Pentest Web para empresas {loc_uf} e em todo o Brasil.
            </p>
            <nav class="footer-nav" aria-label="Links do rodapé">
                <a href="/">Página Inicial</a>
                <a href="/criacao-de-sites/">Criação de Sites</a>
                <a href="{pentest_href}">Pentest Web</a>
                <a href="/programador/">Atendimento em Todo o Brasil</a>
            </nav>
            <p style="font-size: 0.85rem; color: var(--text-light); margin-bottom: 10px;">
                © 2026 Site Profissional. Todos os direitos reservados.
            </p>
            <p style="font-size: 0.85rem; color: var(--text-secondary);">
                SITE DESENVOLVIDO POR <a href="https://siteprofissional.pro" style="color: #2563EB; text-decoration: none; font-weight: 600;">SITEPROFISSIONAL.PRO</a>
            </p>
        </div>
    </footer>

{WHATSAPP_FLOAT_HTML.format(whatsapp_url=whatsapp_url)}
{COMMON_JS}
</body>
</html>
"""


def build_pentest_city_page(city: Dict) -> str:
    """Gera a landing page local de Pentest Web para um dos 20 polos estratégicos."""
    name = city["name"]
    uf = city["uf"]
    state = city["state"]
    prep = city["prep"]
    loc = f"{prep} {name}"
    loc_uf = f"{loc}/{uf}"
    canonical = f"{DOMAIN}/pentest/{city['slug']}/"
    title = make_pentest_title(city)
    description = make_pentest_description(city)
    whatsapp_url = make_whatsapp_url(
        f"Oi Victor, vim pela página de Pentest {loc_uf} (siteprofissional.pro) e quero testar a segurança do site/sistema da minha empresa."
    )
    is_hq = city.get("is_hq", False)

    # Seleciona vizinhos que também possuem página de Pentest
    pentest_neighbors = [nb for nb in city["neighbors"] if nb in PENTEST_SLUGS]
    for fallback in ["sao-paulo", "campinas", "curitiba", "ourinhos", "rio-de-janeiro"]:
        if len(pentest_neighbors) >= 4:
            break
        if fallback != city["slug"] and fallback not in pentest_neighbors:
            pentest_neighbors.append(fallback)
    pentest_neighbors = pentest_neighbors[:4]

    faq_items = [
        (
            f"Como contratar um Pentest de sites ou sistemas web {loc}?",
            f"O processo é direto: você informa pelo WhatsApp qual site, WordPress, loja ou sistema web da sua empresa {loc_uf} deseja avaliar, definimos o escopo, formalizamos a autorização por escrito e iniciamos os testes controlados.",
        ),
        (
            "Qual metodologia é usada no Pentest Web?",
            "Utilizamos testes manuais controlados baseados no padrão internacional OWASP Top 10, somados à verificação de headers HTTP, TLS/SSL, controles de acesso, formulários, plugins/temas (como WordPress) e exposição indevida de dados.",
        ),
        (
            f"O Pentest pode derrubar o site da minha empresa {loc}?",
            "Não. Não executamos ataques de negação de serviço (DDoS) nem ações destrutivas. Todo teste é planejado e controlado para preservar a disponibilidade dos seus serviços online.",
        ),
        (
            "O que está incluso na entrega final?",
            "Entregamos relatório executivo para a diretoria, relatório técnico com evidências e severidade de cada vulnerabilidade, orientação prática de correção e reteste após a correção aplicada.",
        ),
        (
            f"Quanto custa um Pentest Web {loc}?",
            "O investimento é sob consulta conforme o tamanho do site ou sistema web (institucional, WordPress, loja ou área logada). O levantamento de escopo e o orçamento são gratuitos.",
        ),
    ]

    schema = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "WebSite",
                "@id": f"{DOMAIN}/#website",
                "url": f"{DOMAIN}/",
                "name": "Site Profissional",
            },
            {
                "@type": "WebPage",
                "@id": f"{canonical}#webpage",
                "url": canonical,
                "name": title,
                "description": description,
                "isPartOf": {"@id": f"{DOMAIN}/#website"},
                "breadcrumb": {"@id": f"{canonical}#breadcrumb"},
                "dateModified": DATE_MODIFIED,
                "inLanguage": "pt-BR",
            },
            {
                "@type": "BreadcrumbList",
                "@id": f"{canonical}#breadcrumb",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Início", "item": f"{DOMAIN}/"},
                    {"@type": "ListItem", "position": 2, "name": "Pentest", "item": f"{DOMAIN}/pentest/"},
                    {"@type": "ListItem", "position": 3, "name": f"{name}/{uf}", "item": canonical},
                ],
            },
            {
                "@type": "Service",
                "@id": f"{canonical}#service",
                "serviceType": f"Pentest e Auditoria de Segurança de Sites e Aplicações Web {loc}",
                "name": f"Pentest Web {loc_uf} (OWASP Top 10)",
                "description": f"Pentest ético e autorizado para sites institucionais, WordPress, landing pages, lojas e sistemas web de empresas {loc_uf}.",
                "provider": {
                    "@type": "ProfessionalService",
                    "@id": f"{DOMAIN}/#service",
                    "name": "Site Profissional",
                    "url": f"{DOMAIN}/",
                    "telephone": "+5514997715865",
                    "address": {
                        "@type": "PostalAddress",
                        "addressLocality": "Ourinhos",
                        "addressRegion": "SP",
                        "addressCountry": "BR",
                    },
                },
                "areaServed": [
                    {"@type": "City", "name": name},
                    {"@type": "State", "name": state},
                ],
            },
            {
                "@type": "FAQPage",
                "@id": f"{canonical}#faq",
                "mainEntity": [
                    {
                        "@type": "Question",
                        "name": q,
                        "acceptedAnswer": {"@type": "Answer", "text": a},
                    }
                    for q, a in faq_items
                ],
            },
        ],
    }

    neighbors_html = "\n".join(
        f'                    <a href="/pentest/{nb}/" class="neighbor-pill">Pentest {CITY_BY_SLUG[nb]["prep"]} {CITY_BY_SLUG[nb]["name"]}/{CITY_BY_SLUG[nb]["uf"]}</a>'
        for nb in pentest_neighbors
    )

    faq_html = "\n".join(
        f"""                    <div class="faq-item">
                        <button type="button" class="faq-question" onclick="toggleFAQ(this)">
                            <span>{q}</span>
                            <span class="faq-icon">+</span>
                        </button>
                        <div class="faq-answer">
                            <p>{a}</p>
                        </div>
                    </div>"""
        for q, a in faq_items
    )

    badge_text = (
        f"Sede Oficial • Pentest Web em {name}/{uf} e Região"
        if is_hq
        else f"Pentest Web Remoto para Empresas {loc_uf} • OWASP Top 10"
    )

    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">

    <title>{title}</title>
    <meta name="description" content="{description}">
    <link rel="canonical" href="{canonical}">
    <meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large, max-video-preview:-1">

    <!-- Open Graph -->
    <meta property="og:type" content="website">
    <meta property="og:locale" content="pt_BR">
    <meta property="og:url" content="{canonical}">
    <meta property="og:title" content="{title}">
    <meta property="og:description" content="{description}">
    <meta property="og:site_name" content="Site Profissional">
    <meta property="og:image" content="{DOMAIN}/assets/images/foto-victor-siteprofissional.png">
    <meta property="og:image:alt" content="Pentest de Sites e Aplicações Web {loc_uf} - Site Profissional">

    <!-- Twitter Card -->
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:title" content="{title}">
    <meta name="twitter:description" content="{description}">
    <meta name="twitter:image" content="{DOMAIN}/assets/images/foto-victor-siteprofissional.png">

    <!-- Dados Estruturados Schema.org -->
    <script type="application/ld+json">
{json.dumps(schema, ensure_ascii=False, indent=2)}
    </script>

    <!-- Google Analytics 4 -->
    <script async src="https://www.googletagmanager.com/gtag/js?id={GA_ID}"></script>
    <script>
      window.dataLayer = window.dataLayer || [];
      function gtag(){{dataLayer.push(arguments);}}
      gtag('js', new Date());
      gtag('config', '{GA_ID}');
    </script>

    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">

    <style>{COMMON_CSS}    </style>
</head>
<body>

{HEADER_HTML.format(sites_active="", pentest_active=" active", whatsapp_url=whatsapp_url)}

    <main>
        <div class="container">
            <nav class="breadcrumb" aria-label="Migalha de pão">
                <a href="/">Início</a>
                <span>/</span>
                <a href="/pentest/">Pentest</a>
                <span>/</span>
                <span style="color: var(--text-primary); font-weight: 500;">{name}/{uf}</span>
            </nav>
        </div>

        <!-- HERO PENTEST LOCAL -->
        <section class="hero">
            <div class="container">
                <div style="max-width: 860px; margin: 0 auto; text-align: center;">
                    <span class="hero-badge hero-badge-dark">{badge_text}</span>
                    <h1 class="mb-3">
                        Pentest de Sites e Aplicações Web <span style="color: var(--primary);">{loc}</span>
                    </h1>
                    <p style="font-size: 1.16rem; margin-bottom: 34px; max-width: 780px; margin-left: auto; margin-right: auto;">
                        Auditoria ofensiva ética (OWASP Top 10) para {city['profile']} {loc_uf}. Identificamos vulnerabilidades em sites, WordPress, lojas virtuais e sistemas web antes que invasores comprometam seus dados ou sua reputação.
                    </p>
                    <div class="hero-actions">
                        <a href="{whatsapp_url}" class="btn btn-cta" target="_blank" rel="noopener noreferrer" style="padding: 18px 34px;">
                            Solicitar Orçamento de Pentest
                        </a>
                        <a href="/pentest/" class="btn btn-outline" style="padding: 17px 26px;">
                            Ver Metodologia Completa
                        </a>
                    </div>
                    <p style="font-size: 0.92rem; margin-top: 18px;">
                        <span style="color: var(--cta-color); font-weight: 700;">●</span> Autorização formal por escrito • Relatório executivo e técnico + reteste • Orçamento gratuito sob consulta
                    </p>
                </div>
            </div>
        </section>

        <!-- ESCOPO PARA EMPRESAS DA CIDADE -->
        <section style="background: #FFFFFF; border-top: 1px solid var(--border-color); border-bottom: 1px solid var(--border-color);">
            <div class="container">
                <div class="text-center mb-5">
                    <h2 class="mb-2">O que o Pentest protege nas empresas {loc_uf}</h2>
                    <p style="max-width: 720px; margin: 0 auto;">Testes práticos e manuais voltados para o ambiente digital de negócios de {name} ({city['region_label']}).</p>
                </div>
                <div class="grid-3">
                    <article class="card">
                        <div class="icon-box">🛡️</div>
                        <h3 class="mb-2">OWASP Top 10 na Prática</h3>
                        <p>Avaliação controlada de injeções (SQLi, XSS), quebra de controle de acesso, autenticação fraca, sessões inseguras e falhas de configuração.</p>
                    </article>
                    <article class="card">
                        <div class="icon-box">🧩</div>
                        <h3 class="mb-2">Auditoria WordPress e Lojas</h3>
                        <p>Mapeamento de plugins vulneráveis, painéis expostos, permissões indevidas e vetores de invasão frequentes em sites comerciais {loc}.</p>
                    </article>
                    <article class="card">
                        <div class="icon-box">🔐</div>
                        <h3 class="mb-2">Proteção de Dados &amp; LGPD</h3>
                        <p>Identificação de diretórios sensíveis, arquivos de backup expostos, cabeçalhos HTTP ausentes e riscos que podem gerar incidentes de vazamento.</p>
                    </article>
                    <article class="card">
                        <div class="icon-box">📄</div>
                        <h3 class="mb-2">Relatório Executivo + Técnico</h3>
                        <p>Classificação clara por criticidade (Crítico, Alto, Médio e Baixo) com evidências reproduzíveis e recomendações diretas para correção.</p>
                    </article>
                    <article class="card">
                        <div class="icon-box">✅</div>
                        <h3 class="mb-2">Orientação e Reteste Incluso</h3>
                        <p>Acompanhamos as dúvidas de correção da sua equipe e retestamos cada ponto reportado para validar que a falha foi eliminada.</p>
                    </article>
                    <article class="card">
                        <div class="icon-box">🤝</div>
                        <h3 class="mb-2">Atendimento Direto e Sigiloso</h3>
                        <p>Executado por Victor (Certificado Google em TI e Cibersegurança e formação em Cibersegurança e ADS), sob autorização formal e confidencialidade.</p>
                    </article>
                </div>
            </div>
        </section>

        <!-- INVESTIMENTO SOB CONSULTA + CROSS-LINK CRIAÇÃO DE SITES -->
        <section style="background: #F1F5F9;">
            <div class="container">
                <div class="pricing-container">
                    <div class="pricing-box-single">
                        <span class="pricing-badge">🛡️ Pentest Sob Medida {loc_uf}</span>
                        <div class="price-highlight-area">
                            <h2 style="font-size: 1.85rem; margin-bottom: 10px; color: #FFFFFF;">Orçamento Gratuito Sob Consulta</h2>
                            <p style="color: #CBD5E1; max-width: 580px; margin: 0 auto;">
                                Definimos o valor conforme a complexidade do seu site, WordPress, loja virtual ou sistema web {loc}. Envie seu endereço no WhatsApp para receber o escopo e a proposta sem compromisso.
                            </p>
                        </div>
                        <ul class="check-list check-list-dark" style="margin-bottom: 30px;">
                            <li>{CHECK_SVG}<span><strong>Testes éticos e autorizados:</strong> sem derrubar seu site nem afetar vendas.</span></li>
                            <li>{CHECK_SVG}<span><strong>Relatório executivo e técnico:</strong> pronto para diretoria e desenvolvedores.</span></li>
                            <li>{CHECK_SVG}<span><strong>Orientação de correção + reteste:</strong> validação real após os ajustes.</span></li>
                            <li>{CHECK_SVG}<span><strong>Sigilo absoluto:</strong> toda documentação é entregue exclusivamente ao contratante.</span></li>
                        </ul>
                        <a href="{whatsapp_url}" class="btn btn-cta" target="_blank" rel="noopener noreferrer" style="padding: 18px; font-size: 1.1rem;">
                            Pedir Proposta de Pentest {loc}
                        </a>
                    </div>

                    <div class="cross-box">
                        <div>
                            <strong style="display: block; font-size: 1.05rem; margin-bottom: 4px;">🚀 Precisa criar ou refazer seu site {loc} em código puro?</strong>
                            <p style="font-size: 0.92rem; margin: 0;">Desenvolvemos sites novos ultrarrápidos, sem plugins vulneráveis, a partir de R$ 1.000 + R$ 100/mês.</p>
                        </div>
                        <a href="/programador/{city['slug']}/" class="btn btn-primary" style="padding: 12px 20px; white-space: nowrap;">Criação de Sites {loc}</a>
                    </div>
                </div>
            </div>
        </section>

        <!-- FAQ PENTEST LOCAL -->
        <section id="faq">
            <div class="container">
                <div class="text-center mb-5">
                    <h2 class="mb-2">Dúvidas Frequentes sobre Pentest {loc}</h2>
                    <p>Esclarecimentos objetivos antes de iniciar sua auditoria de segurança</p>
                </div>
                <div style="max-width: 820px; margin: 0 auto;">
{faq_html}
                </div>
            </div>
        </section>

        <!-- OUTRAS PRAÇAS DE PENTEST -->
        <section style="background: #FFFFFF; border-top: 1px solid var(--border-color); border-bottom: 1px solid var(--border-color); padding: 48px 0;">
            <div class="container text-center">
                <h2 style="font-size: 1.35rem; margin-bottom: 12px;">Outros polos empresariais atendidos em Pentest Web</h2>
                <p style="font-size: 0.95rem; margin-bottom: 22px;">Atendimento remoto com sigilo total em todo o Brasil:</p>
                <div class="neighbor-links">
{neighbors_html}
                    <a href="/pentest/" class="neighbor-pill" style="border-color: var(--primary); color: var(--primary);">Ver página principal de Pentest &rarr;</a>
                </div>
            </div>
        </section>

        <!-- CTA FINAL -->
        <section style="background: linear-gradient(135deg, #0F172A 0%, #1E40AF 100%); color: white; text-align: center;">
            <div class="container">
                <h2 style="color: white; margin-bottom: 18px;">Proteja o site e os dados da sua empresa {loc}</h2>
                <p style="color: #CBD5E1; max-width: 660px; margin: 0 auto 34px; font-size: 1.12rem;">
                    Solicite agora o levantamento gratuito de escopo e descubra possíveis brechas antes que se tornem um prejuízo.
                </p>
                <a href="{whatsapp_url}" class="btn" target="_blank" rel="noopener noreferrer" style="background: var(--cta-color); color: white; padding: 18px 36px; font-size: 1.15rem; box-shadow: 0 10px 20px rgba(0,0,0,0.25);">
                    Falar com Victor no WhatsApp
                </a>
            </div>
        </section>
    </main>

    <footer>
        <div class="container">
            <div style="font-weight: 800; font-size: 1.4rem; margin-bottom: 12px;">
                <a href="/" style="text-decoration: none; color: var(--text-primary);">Site<span style="color: var(--primary);">Profissional</span></a>
            </div>
            <p style="font-size: 0.9rem; max-width: 540px; margin: 0 auto 20px;">
                Pentest Web (OWASP Top 10) e criação de sites profissionais de alta performance para empresas {loc_uf} e todo o Brasil.
            </p>
            <nav class="footer-nav" aria-label="Links do rodapé">
                <a href="/">Página Inicial</a>
                <a href="/pentest/">Pentest Web</a>
                <a href="/criacao-de-sites/">Criação de Sites</a>
                <a href="/programador/{city['slug']}/">Sites {loc}</a>
            </nav>
            <p style="font-size: 0.85rem; color: var(--text-light); margin-bottom: 10px;">
                © 2026 Site Profissional. Todos os direitos reservados.
            </p>
            <p style="font-size: 0.85rem; color: var(--text-secondary);">
                SITE DESENVOLVIDO POR <a href="https://siteprofissional.pro" style="color: #2563EB; text-decoration: none; font-weight: 600;">SITEPROFISSIONAL.PRO</a>
            </p>
        </div>
    </footer>

{WHATSAPP_FLOAT_HTML.format(whatsapp_url=whatsapp_url)}
{COMMON_JS}
</body>
</html>
"""


def build_programador_hub() -> str:
    """Gera /programador/index.html com cobertura nacional de 58 cidades."""
    title = "Programador e Criação de Sites no Brasil | Cidades"
    # Vamos garantir 50-60 chars exatamente:
    title = pick_meta(
        [
            "Programador e Criação de Sites no Brasil | 58 Cidades",
            "Criação de Sites Profissionais no Brasil | Programador",
        ],
        50,
        60,
        "programador hub title",
    )
    description = pick_meta(
        [
            "Atendimento online em todo o Brasil para criação de sites profissionais, landing pages, SEO, GEO e Pentest web. Confira os principais polos e capitais.",
        ],
        140,
        158,
        "programador hub description",
    )
    whatsapp_url = make_whatsapp_url(
        "Oi Victor, vim pela página de Cidades Atendidas do siteprofissional.pro e quero um orçamento de site profissional para minha empresa."
    )

    regional = [c for c in CITIES if c["group"] == "regional"]
    polos = [c for c in CITIES if c["group"] == "polos"]
    capitais = [c for c in CITIES if c["group"] == "capitais"]

    def render_cards(group_list: List[Dict]) -> str:
        return "\n".join(
            f'            <a href="/programador/{c["slug"]}/" class="city-card"><strong>{c["name"]} ({c["uf"]})</strong><span>Criação de Sites {c["prep"]} {c["name"]} &rarr;</span></a>'
            for c in group_list
        )

    schema = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "WebSite",
                "@id": f"{DOMAIN}/#website",
                "url": f"{DOMAIN}/",
                "name": "Site Profissional",
            },
            {
                "@type": "CollectionPage",
                "@id": f"{DOMAIN}/programador/#webpage",
                "url": f"{DOMAIN}/programador/",
                "name": title,
                "description": description,
                "isPartOf": {"@id": f"{DOMAIN}/#website"},
                "breadcrumb": {"@id": f"{DOMAIN}/programador/#breadcrumb"},
                "dateModified": DATE_MODIFIED,
                "inLanguage": "pt-BR",
            },
            {
                "@type": "BreadcrumbList",
                "@id": f"{DOMAIN}/programador/#breadcrumb",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Início", "item": f"{DOMAIN}/"},
                    {"@type": "ListItem", "position": 2, "name": "Atendimento no Brasil", "item": f"{DOMAIN}/programador/"},
                ],
            },
            {
                "@type": "ItemList",
                "@id": f"{DOMAIN}/programador/#cidades",
                "name": "Principais Cidades Atendidas para Criação de Sites",
                "numberOfItems": len(CITIES),
                "itemListElement": [
                    {
                        "@type": "ListItem",
                        "position": idx + 1,
                        "name": f"Programador {c['prep']} {c['name']}/{c['uf']}",
                        "url": f"{DOMAIN}/programador/{c['slug']}/",
                    }
                    for idx, c in enumerate(CITIES)
                ],
            },
        ],
    }

    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">

    <title>{title}</title>
    <meta name="description" content="{description}">
    <link rel="canonical" href="{DOMAIN}/programador/">
    <meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large, max-video-preview:-1">

    <!-- Open Graph -->
    <meta property="og:type" content="website">
    <meta property="og:locale" content="pt_BR">
    <meta property="og:url" content="{DOMAIN}/programador/">
    <meta property="og:title" content="{title}">
    <meta property="og:description" content="{description}">
    <meta property="og:site_name" content="Site Profissional">
    <meta property="og:image" content="{DOMAIN}/assets/images/foto-victor-siteprofissional.png">

    <!-- Twitter Card -->
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:title" content="{title}">
    <meta name="twitter:description" content="{description}">
    <meta name="twitter:image" content="{DOMAIN}/assets/images/foto-victor-siteprofissional.png">

    <!-- Dados Estruturados Schema.org -->
    <script type="application/ld+json">
{json.dumps(schema, ensure_ascii=False, indent=2)}
    </script>

    <!-- Google Analytics 4 -->
    <script async src="https://www.googletagmanager.com/gtag/js?id={GA_ID}"></script>
    <script>
      window.dataLayer = window.dataLayer || [];
      function gtag(){{dataLayer.push(arguments);}}
      gtag('js', new Date());
      gtag('config', '{GA_ID}');
    </script>

    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">

    <style>{COMMON_CSS}
        .city-grid {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(230px, 1fr)); gap: 15px; margin-bottom: 48px; }}
        .city-card {{ display: flex; flex-direction: column; padding: 18px 20px; background: var(--bg-surface); border: 1px solid var(--border-color); border-radius: 10px; text-decoration: none; color: var(--text-primary); transition: all 0.2s ease; box-shadow: var(--shadow-sm); }}
        .city-card:hover {{ transform: translateY(-3px); border-color: var(--primary); box-shadow: var(--shadow-md); }}
        .city-card strong {{ font-size: 1.02rem; margin-bottom: 4px; color: var(--text-primary); }}
        .city-card span {{ font-size: 0.84rem; color: var(--primary); font-weight: 500; }}
        .section-title {{ font-size: 1.5rem; margin-bottom: 22px; border-bottom: 2px solid #E2E8F0; padding-bottom: 10px; }}
    </style>
</head>
<body>

{HEADER_HTML.format(sites_active=" active", pentest_active="", whatsapp_url=whatsapp_url)}

    <main>
        <div class="container">
            <nav class="breadcrumb" aria-label="Migalha de pão">
                <a href="/">Início</a>
                <span>/</span>
                <span style="color: var(--text-primary); font-weight: 500;">Atendimento em Todo o Brasil</span>
            </nav>
        </div>

        <section class="hero" style="padding: 46px 0 36px;">
            <div class="container text-center">
                <span class="hero-badge">Atendimento 100% Online em Todas as Cidades do Brasil</span>
                <h1 class="mb-3">Criação de Sites Profissionais em Todo o Brasil</h1>
                <p style="max-width: 780px; margin: 0 auto 28px; font-size: 1.12rem;">
                    Atendemos empresas, clínicas, escritórios e profissionais liberais de <strong>qualquer cidade do Brasil</strong> direto com o programador Victor. Mesmo que sua cidade não esteja listada abaixo, basta chamar no WhatsApp.
                </p>
                <div class="hero-actions">
                    <a href="{whatsapp_url}" target="_blank" rel="noopener noreferrer" class="btn btn-cta" style="padding: 16px 30px;">Solicitar Orçamento no WhatsApp</a>
                    <a href="/pentest/" class="btn btn-outline" style="padding: 15px 24px;">Ver Pentest &amp; Segurança Web</a>
                </div>
            </div>
        </section>

        <section style="padding-top: 24px;">
            <div class="container">
                <h2 class="section-title">📍 Sede e Polo Regional (Interior de SP e Norte do PR)</h2>
                <div class="city-grid">
{render_cards(regional)}
                </div>

                <h2 class="section-title">🏙️ Grandes Polos Econômicos e Regiões Metropolitanas</h2>
                <div class="city-grid">
{render_cards(polos)}
                </div>

                <h2 class="section-title">🏛️ Todas as 27 Capitais do Brasil</h2>
                <div class="city-grid">
{render_cards(capitais)}
                </div>
            </div>
        </section>
    </main>

    <footer>
        <div class="container">
            <div style="font-weight: 800; font-size: 1.4rem; margin-bottom: 12px;">
                <a href="/" style="text-decoration: none; color: var(--text-primary);">Site<span style="color: var(--primary);">Profissional</span></a>
            </div>
            <p style="font-size: 0.9rem; max-width: 560px; margin: 0 auto 20px;">
                Atendimento remoto e ágil em todo o território nacional para criação de sites profissionais, SEO, GEO e Pentest Web.
            </p>
            <nav class="footer-nav" aria-label="Links do rodapé">
                <a href="/">Página Inicial</a>
                <a href="/criacao-de-sites/">Criação de Sites</a>
                <a href="/pentest/">Pentest Web</a>
                <a href="/programador/ourinhos/">Sites em Ourinhos/SP</a>
            </nav>
            <p style="font-size: 0.85rem; color: var(--text-light); margin-bottom: 10px;">
                © 2026 Site Profissional. Todos os direitos reservados.
            </p>
            <p style="font-size: 0.85rem; color: var(--text-secondary);">
                SITE DESENVOLVIDO POR <a href="https://siteprofissional.pro" style="color: #2563EB; text-decoration: none; font-weight: 600;">SITEPROFISSIONAL.PRO</a>
            </p>
        </div>
    </footer>

{WHATSAPP_FLOAT_HTML.format(whatsapp_url=whatsapp_url)}
{COMMON_JS}
</body>
</html>
"""


def build_sitemap() -> str:
    """Gera sitemap.xml canônico contendo apenas URLs públicas indexáveis."""
    entries = [
        (f"{DOMAIN}/", DATE_MODIFIED),
        (f"{DOMAIN}/criacao-de-sites/", DATE_MODIFIED),
        (f"{DOMAIN}/pentest/", DATE_MODIFIED),
        (f"{DOMAIN}/programador/", DATE_MODIFIED),
    ]
    for city in CITIES:
        entries.append((f"{DOMAIN}/programador/{city['slug']}/", DATE_MODIFIED))
    for city in PENTEST_CITIES:
        entries.append((f"{DOMAIN}/pentest/{city['slug']}/", DATE_MODIFIED))

    # Páginas públicas pré-existentes no domínio
    extra_pages = [
        ("rc-ciclo-anual/", "2026-10-06"),
        ("rc-ciclo-diario/", "2026-09-28"),
        ("rc-ritmos-basicos-da-vida/", "2026-09-30"),
        ("seuestudiodigital/", "2026-02-02"),
    ]
    for rel_path, lastmod in extra_pages:
        if (ROOT / rel_path / "index.html").exists():
            entries.append((f"{DOMAIN}/{rel_path}", lastmod))

    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
    ]
    for loc, lastmod in entries:
        lines.append("  <url>")
        lines.append(f"    <loc>{loc}</loc>")
        lines.append(f"    <lastmod>{lastmod}</lastmod>")
        lines.append("  </url>")
    lines.append("</urlset>\n")
    return "\n".join(lines)


def main() -> None:
    # 1. Hub /programador/
    hub_path = ROOT / "programador" / "index.html"
    hub_path.parent.mkdir(parents=True, exist_ok=True)
    hub_path.write_text(build_programador_hub(), encoding="utf-8")

    # 2. 58 páginas /programador/<cidade>/
    for city in CITIES:
        out = ROOT / "programador" / city["slug"] / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(build_programador_city_page(city), encoding="utf-8")

    # 3. 20 páginas /pentest/<cidade>/
    for city in PENTEST_CITIES:
        out = ROOT / "pentest" / city["slug"] / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(build_pentest_city_page(city), encoding="utf-8")

    # 4. Sitemap oficial na raiz
    (ROOT / "sitemap.xml").write_text(build_sitemap(), encoding="utf-8")

    print(
        f"OK! Gerados: 1 hub (/programador/), {len(CITIES)} cidades em /programador/<cidade>/, "
        f"{len(PENTEST_CITIES)} polos em /pentest/<cidade>/ e sitemap.xml atualizado."
    )


if __name__ == "__main__":
    main()
