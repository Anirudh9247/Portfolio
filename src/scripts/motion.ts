/**
 * Progressive-enhancement scroll mask reveal using IntersectionObserver.
 * Uses asynchronous intersection callbacks (zero forced reflow on load).
 * If JS fails or IntersectionObserver is unavailable, all content stays visible.
 */
const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
const targets = document.querySelectorAll<HTMLElement>('[data-reveal]');

if (targets.length > 0 && 'IntersectionObserver' in window && !reducedMotion.matches) {
  document.documentElement.dataset.motionReady = 'true';

  const reveal = (el: HTMLElement) => {
    el.classList.add('is-revealed');
  };

  const observer = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          reveal(entry.target as HTMLElement);
          observer.unobserve(entry.target);
        }
      });
    },
    {
      threshold: 0.01,
      rootMargin: '40px 0px 0px 0px',
    }
  );

  targets.forEach((el) => observer.observe(el));

  // If user turns on reduced motion dynamically, reveal everything immediately
  reducedMotion.addEventListener?.('change', (event) => {
    if (event.matches) {
      targets.forEach((el) => reveal(el));
      observer.disconnect();
    }
  });
}
