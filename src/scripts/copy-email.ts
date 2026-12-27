const copyBtn = document.querySelector<HTMLButtonElement>('[data-copy-email]');
const statusEl = document.querySelector<HTMLElement>('[data-copy-status]');

if (copyBtn && statusEl) {
  const email = copyBtn.dataset.copyEmail ?? '';
  const defaultLabel = copyBtn.textContent?.trim() ?? 'Copy email';
  let resetTimer: number | undefined;

  const showFeedback = (message: string, buttonText: string) => {
    statusEl.textContent = message;
    copyBtn.textContent = buttonText;
    window.clearTimeout(resetTimer);
    resetTimer = window.setTimeout(() => {
      copyBtn.textContent = defaultLabel;
    }, 3000);
  };

  copyBtn.addEventListener('click', async () => {
    if (!email) return;

    try {
      if (navigator.clipboard && window.isSecureContext) {
        await navigator.clipboard.writeText(email);
      } else {
        const helper = document.createElement('textarea');
        helper.value = email;
        helper.setAttribute('readonly', '');
        helper.style.position = 'fixed';
        helper.style.opacity = '0';
        document.body.appendChild(helper);
        helper.select();
        document.execCommand('copy');
        document.body.removeChild(helper);
      }
      showFeedback(`Copied ${email} to clipboard.`, 'Copied!');
    } catch {
      showFeedback(`Could not copy automatically. Email: ${email}`, 'Copy failed');
    }
  });
}
