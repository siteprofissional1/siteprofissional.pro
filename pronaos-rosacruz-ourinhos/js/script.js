/**
 * Pronaos Rosacruz Ourinhos — AMORC
 * Script Vanilla ES6+ para interações essenciais:
 * 1. Menu mobile acessível (aria-expanded, Escape e fechamento ao clicar em links)
 * 2. Cópia da chave Pix (CNPJ) na página da Lei de AMRA com fallback e aria-live
 */

(function () {
  'use strict';

  /* ------------------------------------------------------------------------
     1. Menu Mobile Acessível
     ------------------------------------------------------------------------ */
  const botaoMenu = document.querySelector('[data-nav-toggle]');
  const navPrincipal = document.querySelector('[data-site-nav]');

  if (botaoMenu && navPrincipal) {
    const fecharMenu = () => {
      navPrincipal.classList.remove('aberto');
      botaoMenu.setAttribute('aria-expanded', 'false');
      botaoMenu.setAttribute('aria-label', 'Abrir menu de navegação');
    };

    const alternarMenu = () => {
      const estaAberto = navPrincipal.classList.toggle('aberto');
      botaoMenu.setAttribute('aria-expanded', String(estaAberto));
      botaoMenu.setAttribute(
        'aria-label',
        estaAberto ? 'Fechar menu de navegação' : 'Abrir menu de navegação'
      );
    };

    botaoMenu.addEventListener('click', alternarMenu);

    // Fecha o menu ao selecionar qualquer link em telas menores
    navPrincipal.querySelectorAll('a').forEach((link) => {
      link.addEventListener('click', fecharMenu);
    });

    // Fecha com tecla Escape devolvendo o foco ao botão
    document.addEventListener('keydown', (evento) => {
      if (evento.key === 'Escape' && navPrincipal.classList.contains('aberto')) {
        fecharMenu();
        botaoMenu.focus();
      }
    });
  }

  /* ------------------------------------------------------------------------
     2. Copiar Chave Pix (CNPJ) — Lei de AMRA
     Suporta botões com data-copy-pix="<valor>" e atualiza região aria-live
     ------------------------------------------------------------------------ */
  const botoesCopiar = document.querySelectorAll('[data-copy-pix]');
  const feedbackPix = document.querySelector('[data-pix-feedback]');

  /**
   * Copia texto usando Clipboard API moderna com fallback seguro via textarea
   * @param {string} texto
   * @returns {Promise<boolean>}
   */
  async function copiarTextoSeguro(texto) {
    if (navigator.clipboard && window.isSecureContext) {
      try {
        await navigator.clipboard.writeText(texto);
        return true;
      } catch (_) {
        // Segue para o fallback abaixo caso o navegador restrinja clipboard
      }
    }

    try {
      const campoTemp = document.createElement('textarea');
      campoTemp.value = texto;
      campoTemp.setAttribute('readonly', '');
      campoTemp.style.position = 'fixed';
      campoTemp.style.opacity = '0';
      campoTemp.style.left = '-9999px';
      document.body.appendChild(campoTemp);
      campoTemp.select();
      const copiado = document.execCommand('copy');
      document.body.removeChild(campoTemp);
      return Boolean(copiado);
    } catch (_) {
      return false;
    }
  }

  let temporizadorFeedback = null;

  botoesCopiar.forEach((botao) => {
    const rotuloOriginal = botao.querySelector('[data-copy-label]');
    const textoInicial = rotuloOriginal ? rotuloOriginal.textContent : botao.textContent;

    botao.addEventListener('click', async () => {
      const valor = botao.getAttribute('data-copy-pix') || '';
      const descricao = botao.getAttribute('data-copy-desc') || valor;
      const sucesso = await copiarTextoSeguro(valor);

      if (sucesso) {
        if (rotuloOriginal) {
          rotuloOriginal.textContent = 'Chave Pix copiada!';
        }
        if (feedbackPix) {
          feedbackPix.textContent = `Chave Pix CNPJ (${descricao}) copiada. Abra o aplicativo do seu banco, selecione Pix por CNPJ e cole a chave.`;
        }
      } else if (feedbackPix) {
        feedbackPix.textContent = `Não foi possível copiar automaticamente. Selecione e copie manualmente o CNPJ: ${valor}`;
      }

      clearTimeout(temporizadorFeedback);
      temporizadorFeedback = window.setTimeout(() => {
        if (rotuloOriginal) {
          rotuloOriginal.textContent = textoInicial;
        }
      }, 3200);
    });
  });
})();
