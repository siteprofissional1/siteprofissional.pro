/**
 * Old Barbearia — Interações da Landing Page Onepage
 * - Alternador de tema Preto (padrão) / Branco com persistência em localStorage
 * - Menu mobile acessível
 * - Galeria progressiva: exibe 10 cortes inicialmente e libera de 10 em 10 com "Ver mais cortes"
 * - Lightbox acessível com navegação por teclado (← → ESC) e botões Anterior/Próxima
 * - Scroll-reveal leve via IntersectionObserver
 */

document.addEventListener('DOMContentLoaded', () => {
  // 1. Alternador de Tema (Padrão: dark / preto -> alterna para light / branco)
  const root = document.documentElement;
  const themeBtn = document.querySelector('[data-theme-toggle]');
  const iconSun = document.querySelector('[data-icon-sun]');
  const iconMoon = document.querySelector('[data-icon-moon]');
  const STORAGE_KEY = 'oldbarbearia-theme';

  const applyTheme = (theme) => {
    const isLight = theme === 'light';
    if (isLight) {
      root.setAttribute('data-theme', 'light');
    } else {
      root.removeAttribute('data-theme');
    }

    if (themeBtn) {
      themeBtn.setAttribute('aria-pressed', String(isLight));
      themeBtn.setAttribute('aria-label', isLight ? 'Mudar para fundo preto' : 'Mudar para fundo branco');
    }
    if (iconSun && iconMoon) {
      iconSun.style.display = isLight ? 'none' : 'block';
      iconMoon.style.display = isLight ? 'block' : 'none';
    }
  };

  // Inicializa com preferência salva ou padrão "dark" (preto)
  const savedTheme = localStorage.getItem(STORAGE_KEY) || 'dark';
  applyTheme(savedTheme);

  if (themeBtn) {
    themeBtn.addEventListener('click', () => {
      const next = root.getAttribute('data-theme') === 'light' ? 'dark' : 'light';
      localStorage.setItem(STORAGE_KEY, next);
      applyTheme(next);
    });
  }

  // 2. Menu mobile
  const menuToggle = document.querySelector('[data-menu-toggle]');
  const navLinks = document.querySelector('[data-nav-links]');

  if (menuToggle && navLinks) {
    menuToggle.addEventListener('click', () => {
      const expanded = menuToggle.getAttribute('aria-expanded') === 'true';
      menuToggle.setAttribute('aria-expanded', String(!expanded));
      navLinks.classList.toggle('is-open', !expanded);
    });

    navLinks.querySelectorAll('a').forEach((link) => {
      link.addEventListener('click', () => {
        menuToggle.setAttribute('aria-expanded', 'false');
        navLinks.classList.remove('is-open');
      });
    });
  }

  // 3. Galeria progressiva (10 fotos iniciais + botão "Ver mais cortes" de 10 em 10)
  const galleryGrid = document.querySelector('[data-gallery-grid]');
  const loadMoreBtn = document.querySelector('[data-gallery-more]');
  const galleryCount = document.querySelector('[data-gallery-count]');
  const galleryCards = galleryGrid ? Array.from(galleryGrid.querySelectorAll('.gallery-card')) : [];
  const PAGE_SIZE = 10;
  let visibleCount = Math.min(PAGE_SIZE, galleryCards.length);

  const renderGalleryPagination = () => {
    if (!galleryGrid || galleryCards.length === 0) return;

    galleryCards.forEach((card, index) => {
      card.classList.toggle('is-collapsed', index >= visibleCount);
    });

    if (galleryCount) {
      galleryCount.textContent = `Mostrando ${visibleCount} de ${galleryCards.length} cortes`;
    }

    if (loadMoreBtn) {
      const remaining = galleryCards.length - visibleCount;
      if (remaining <= 0) {
        loadMoreBtn.style.display = 'none';
      } else {
        loadMoreBtn.style.display = 'inline-flex';
      }
    }
  };

  if (galleryGrid && loadMoreBtn) {
    renderGalleryPagination();
    loadMoreBtn.addEventListener('click', () => {
      visibleCount = Math.min(visibleCount + PAGE_SIZE, galleryCards.length);
      renderGalleryPagination();
    });
  }

  // 4. Lightbox acessível da galeria (com navegação entre fotos visíveis)
  const lightbox = document.querySelector('[data-lightbox]');
  const lightboxImg = document.querySelector('[data-lightbox-img]');
  const lightboxCaption = document.querySelector('[data-lightbox-caption]');
  const lightboxClose = document.querySelector('[data-lightbox-close]');
  const lightboxPrev = document.querySelector('[data-lightbox-prev]');
  const lightboxNext = document.querySelector('[data-lightbox-next]');
  const allCards = Array.from(document.querySelectorAll('.gallery-card'));
  let activeIndex = -1;

  const getOpenableCards = () => allCards.filter((card) => !card.classList.contains('is-collapsed'));

  const showLightboxAt = (index) => {
    const cards = getOpenableCards();
    if (!cards.length || !lightboxImg || !lightboxCaption) return;
    activeIndex = (index + cards.length) % cards.length;
    const img = cards[activeIndex].querySelector('img');
    if (!img) return;
    lightboxImg.src = img.src;
    lightboxImg.alt = img.alt;
    lightboxCaption.textContent = `Old Barbearia · Daniel barbeiro (${activeIndex + 1}/${cards.length})`;
  };

  const closeLightbox = () => {
    if (!lightbox) return;
    lightbox.classList.remove('is-open');
    lightbox.setAttribute('aria-hidden', 'true');
  };

  if (lightbox && lightboxImg && lightboxCaption) {
    allCards.forEach((card) => {
      card.addEventListener('click', () => {
        const cards = getOpenableCards();
        const idx = cards.indexOf(card);
        if (idx === -1) return;
        showLightboxAt(idx);
        lightbox.classList.add('is-open');
        lightbox.setAttribute('aria-hidden', 'false');
      });
    });

    if (lightboxPrev) {
      lightboxPrev.addEventListener('click', () => showLightboxAt(activeIndex - 1));
    }
    if (lightboxNext) {
      lightboxNext.addEventListener('click', () => showLightboxAt(activeIndex + 1));
    }
    if (lightboxClose) {
      lightboxClose.addEventListener('click', closeLightbox);
    }

    lightbox.addEventListener('click', (event) => {
      if (event.target === lightbox) closeLightbox();
    });

    document.addEventListener('keydown', (event) => {
      if (!lightbox.classList.contains('is-open')) return;
      if (event.key === 'Escape') closeLightbox();
      if (event.key === 'ArrowLeft') showLightboxAt(activeIndex - 1);
      if (event.key === 'ArrowRight') showLightboxAt(activeIndex + 1);
    });
  }

  // 5. Animação suave de entrada no viewport
  const revealEls = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window && revealEls.length > 0) {
    const observer = new IntersectionObserver(
      (entries, obs) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            entry.target.classList.add('is-visible');
            obs.unobserve(entry.target);
          }
        });
      },
      { threshold: 0.08 }
    );
    revealEls.forEach((el) => observer.observe(el));
  } else {
    revealEls.forEach((el) => el.classList.add('is-visible'));
  }
});
