/* ==========================================================================
   Old Barbearia — Scripts da Página /bio
   - Alternância de tema (preto/branco) sincronizada com o restante do site
   - Indicador automático de "Aberto agora / Fechado" no horário de Brasília
   - Copiar endereço e compartilhar link da bio
   ========================================================================== */

document.addEventListener('DOMContentLoaded', () => {
  // 1. Alternância de tema (claro / escuro)
  const themeBtn = document.getElementById('themeBtn');
  const iconSun = document.getElementById('iconSun');
  const iconMoon = document.getElementById('iconMoon');

  const syncThemeIcons = () => {
    const isLight = document.documentElement.getAttribute('data-theme') === 'light';
    if (iconSun && iconMoon) {
      iconSun.style.display = isLight ? 'none' : 'block';
      iconMoon.style.display = isLight ? 'block' : 'none';
    }
    if (themeBtn) {
      themeBtn.setAttribute(
        'aria-label',
        isLight ? 'Mudar para fundo preto' : 'Mudar para fundo branco'
      );
    }
  };

  syncThemeIcons();

  if (themeBtn) {
    themeBtn.addEventListener('click', () => {
      const isLight = document.documentElement.getAttribute('data-theme') === 'light';
      if (isLight) {
        document.documentElement.removeAttribute('data-theme');
        localStorage.setItem('oldbarbearia-theme', 'dark');
      } else {
        document.documentElement.setAttribute('data-theme', 'light');
        localStorage.setItem('oldbarbearia-theme', 'light');
      }
      syncThemeIcons();
    });
  }

  // 2. Indicador de funcionamento em tempo real (fuso America/Sao_Paulo)
  const statusText = document.getElementById('statusText');
  const statusDot = document.getElementById('statusDot');

  const updateOpenStatus = () => {
    if (!statusText || !statusDot) return;

    const now = new Date();
    const parts = new Intl.DateTimeFormat('en-US', {
      timeZone: 'America/Sao_Paulo',
      weekday: 'short',
      hour: '2-digit',
      minute: '2-digit',
      hour12: false
    }).formatToParts(now);

    const weekday = parts.find((p) => p.type === 'weekday')?.value || '';
    const hour = parseInt(parts.find((p) => p.type === 'hour')?.value || '0', 10);
    const minute = parseInt(parts.find((p) => p.type === 'minute')?.value || '0', 10);
    const totalMinutes = hour * 60 + minute;

    const isTueToFri = ['Tue', 'Wed', 'Thu', 'Fri'].includes(weekday);
    const isSat = weekday === 'Sat';

    let isOpen = false;
    if (isTueToFri && totalMinutes >= 10 * 60 && totalMinutes < 20 * 60) {
      isOpen = true;
    } else if (isSat && totalMinutes >= 9 * 60 && totalMinutes < 17 * 60) {
      isOpen = true;
    }

    if (isOpen) {
      statusText.textContent = isSat ? 'Aberto agora · até 17h' : 'Aberto agora · até 20h';
      statusDot.classList.remove('is-closed');
    } else {
      statusText.textContent = 'Fechado agora · Agende no Zap';
      statusDot.classList.add('is-closed');
    }
  };

  updateOpenStatus();

  // 3. Feedback visual (toast)
  const toastEl = document.getElementById('toast');
  let toastTimer = null;

  const showToast = (message) => {
    if (!toastEl) return;
    toastEl.textContent = message;
    toastEl.classList.add('is-visible');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => {
      toastEl.classList.remove('is-visible');
    }, 2400);
  };

  // 4. Botão de copiar endereço
  const copyAddressBtn = document.getElementById('copyAddressBtn');
  if (copyAddressBtn) {
    copyAddressBtn.addEventListener('click', async () => {
      const address = 'Rua Dom José Marello, 540 - Vila Mano, Ourinhos - SP, 19912-040';
      try {
        await navigator.clipboard.writeText(address);
        showToast('Endereço copiado!');
      } catch {
        showToast('Rua Dom José Marello, 540 · Vila Mano');
      }
    });
  }

  // 5. Botão de compartilhar página da bio
  const shareBtn = document.getElementById('shareBtn');
  if (shareBtn) {
    shareBtn.addEventListener('click', async () => {
      const shareData = {
        title: 'Old Barbearia — Barbeiro Daniel (Ourinhos, SP)',
        text: 'Agende seu corte ou barba na Old Barbearia na Vila Mano em Ourinhos/SP.',
        url: window.location.href
      };

      if (navigator.share) {
        try {
          await navigator.share(shareData);
          return;
        } catch {
          // Usuário cancelou o compartilhamento nativo
          return;
        }
      }

      try {
        await navigator.clipboard.writeText(window.location.href);
        showToast('Link da bio copiado!');
      } catch {
        showToast('Copie o link na barra do navegador.');
      }
    });
  }
});
