/**
 * Accessible progressive-enhancement card flip for "Behind the scenes".
 *
 * Triggers:
 *   - Clicking / tapping the cover image itself (when enhanced)
 *   - Clicking / pressing Enter or Space on the labeled "Behind the scenes" / "Back to cover" button
 *   - Clicking "Back to cover" inside the back panel
 *
 * Accessibility:
 *   - Only the active face is interactive/readable; the hidden face gets `inert` and `aria-hidden="true"`.
 *   - All flip toggle buttons stay synced on `aria-pressed` and announce changes via `aria-live="polite"`.
 *   - Without JS, both cover and process notes stack visibly and flip buttons stay inactive/hidden.
 */

const initCardFlips = () => {
  const cards = document.querySelectorAll<HTMLElement>('[data-flip-card]');
  const reducedMotionQuery = window.matchMedia('(prefers-reduced-motion: reduce)');

  cards.forEach((card) => {
    const toggleButtons = card.querySelectorAll<HTMLButtonElement>('[data-flip-toggle]');
    const labelButton = card.querySelector<HTMLButtonElement>('[data-flip-label-btn]');
    const front = card.querySelector<HTMLElement>('[data-flip-front]');
    const back = card.querySelector<HTMLElement>('[data-flip-back]');
    const status = card.querySelector<HTMLElement>('[data-flip-status]');

    if (toggleButtons.length === 0 || !front || !back) return;

    const title = card.dataset.projectTitle ?? 'this project';

    const setFlipped = (flipped: boolean, announce: boolean) => {
      card.dataset.flipped = flipped ? 'true' : 'false';

      toggleButtons.forEach((btn) => {
        btn.setAttribute('aria-pressed', flipped ? 'true' : 'false');
      });

      if (labelButton) {
        labelButton.textContent = flipped ? 'Back to cover' : 'Behind the scenes';
      }

      // Prevent hidden side from being focusable or read aloud
      if (flipped) {
        front.setAttribute('inert', '');
        front.setAttribute('aria-hidden', 'true');
        back.removeAttribute('inert');
        back.setAttribute('aria-hidden', 'false');
      } else {
        back.setAttribute('inert', '');
        back.setAttribute('aria-hidden', 'true');
        front.removeAttribute('inert');
        front.setAttribute('aria-hidden', 'false');
      }

      if (announce && status) {
        status.textContent = flipped
          ? `Showing behind the scenes notes for ${title}.`
          : `Showing cover for ${title}.`;
      }
    };

    const syncMotionMode = () => {
      card.dataset.reducedMotion = reducedMotionQuery.matches ? 'true' : 'false';
    };
    syncMotionMode();
    reducedMotionQuery.addEventListener?.('change', syncMotionMode);

    // Enable enhanced state and set initial front-facing state
    card.dataset.flipEnhanced = 'true';
    setFlipped(false, false);

    toggleButtons.forEach((btn) => {
      btn.addEventListener('click', () => {
        const currentlyFlipped = card.dataset.flipped === 'true';
        const nextFlipped = !currentlyFlipped;
        setFlipped(nextFlipped, true);

        // Move focus cleanly to the visible control when triggered from the hidden-soon face
        if (btn.closest('[data-flip-front]') && labelButton) {
          labelButton.focus();
        } else if (btn.closest('[data-flip-back]') && labelButton) {
          labelButton.focus();
        }
      });
    });
  });
};

initCardFlips();
