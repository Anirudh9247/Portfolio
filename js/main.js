/**
 * ==========================================================================
 * PORTFOLIO INTERACTIVE CONTROLLER (main.js)
 * ==========================================================================
 */

document.addEventListener('DOMContentLoaded', () => {
  initThemeSystem();
  initNavigation();
  initScrollReveal();
  initClipboardFeature();
  initProjectFilter();
  initCopyrightYear();
});

/**
 * 1. THEME TOGGLE & PERSISTENCE
 */
function initThemeSystem() {
  const themeToggleBtn = document.getElementById('theme-toggle');
  const themeIcon = document.getElementById('theme-icon');
  const htmlRoot = document.documentElement;

  // Retrieve stored theme or system preference
  const systemPrefersDark = window.matchMedia('(prefers-color-scheme: dark)').matches;
  const savedTheme = localStorage.getItem('site_theme') || (systemPrefersDark ? 'dark' : 'light');

  applyTheme(savedTheme);

  themeToggleBtn?.addEventListener('click', () => {
    const currentTheme = htmlRoot.getAttribute('data-theme') || 'dark';
    const nextTheme = currentTheme === 'dark' ? 'light' : 'dark';
    applyTheme(nextTheme);
    localStorage.setItem('site_theme', nextTheme);
  });

  function applyTheme(theme) {
    htmlRoot.setAttribute('data-theme', theme);
    if (themeIcon) {
      themeIcon.textContent = theme === 'dark' ? '☼' : '☾';
      themeToggleBtn?.setAttribute('aria-label', `Switch to ${theme === 'dark' ? 'light' : 'dark'} mode`);
    }
  }

  // Listen for OS system theme changes
  window.matchMedia('(prefers-color-scheme: dark)').addEventListener('change', (e) => {
    if (!localStorage.getItem('site_theme')) {
      applyTheme(e.matches ? 'dark' : 'light');
    }
  });
}

/**
 * 2. NAVIGATION & SCROLLSPY
 */
function initNavigation() {
  const navLinks = document.querySelectorAll('.nav-link');
  const sections = document.querySelectorAll('section[id]');
  const mobileMenuBtn = document.getElementById('mobile-menu-btn');
  const mobileDrawer = document.getElementById('mobile-nav-drawer');
  const mobileNavLinks = document.querySelectorAll('.mobile-nav-link');

  // Mobile Drawer Toggle
  mobileMenuBtn?.addEventListener('click', () => {
    const isOpen = mobileDrawer?.classList.contains('open');
    if (isOpen) {
      closeMobileMenu();
    } else {
      openMobileMenu();
    }
  });

  function openMobileMenu() {
    mobileDrawer?.classList.add('open');
    mobileMenuBtn?.setAttribute('aria-expanded', 'true');
    mobileMenuBtn?.setAttribute('aria-label', 'Close navigation menu');
    document.body.style.overflow = 'hidden';
  }

  function closeMobileMenu() {
    mobileDrawer?.classList.remove('open');
    mobileMenuBtn?.setAttribute('aria-expanded', 'false');
    mobileMenuBtn?.setAttribute('aria-label', 'Open navigation menu');
    document.body.style.overflow = '';
  }

  mobileNavLinks.forEach(link => {
    link.addEventListener('click', () => {
      closeMobileMenu();
    });
  });

  // IntersectionObserver for High-Accuracy Scrollspy
  if ('IntersectionObserver' in window && sections.length > 0) {
    const observerOptions = {
      root: null,
      rootMargin: '-20% 0px -70% 0px',
      threshold: 0
    };

    const observer = new IntersectionObserver((entries) => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          const currentId = entry.target.getAttribute('id');
          navLinks.forEach(link => {
            if (link.getAttribute('href') === `#${currentId}`) {
              link.classList.add('active');
            } else {
              link.classList.remove('active');
            }
          });
        }
      });
    }, observerOptions);

    sections.forEach(section => observer.observe(section));
  }
}

/**
 * 3. SCROLL-TRIGGERED REVEAL ANIMATIONS
 */
function initScrollReveal() {
  const revealElements = document.querySelectorAll('.reveal-on-scroll');
  if ('IntersectionObserver' in window && revealElements.length > 0) {
    const revealObserver = new IntersectionObserver((entries, observer) => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          entry.target.classList.add('is-visible');
          observer.unobserve(entry.target);
        }
      });
    }, {
      threshold: 0.08,
      rootMargin: '0px 0px -40px 0px'
    });

    revealElements.forEach(el => revealObserver.observe(el));
  } else {
    revealElements.forEach(el => el.classList.add('is-visible'));
  }
}

/**
 * 4. 1-CLICK CLIPBOARD COPY WITH TOAST FEEDBACK
 */
function initClipboardFeature() {
  const copyBtn = document.getElementById('copy-email-btn');
  const emailElement = document.getElementById('email-address-text');
  const toast = document.getElementById('toast-notice');
  const toastMessage = document.getElementById('toast-message');

  let toastTimer;

  copyBtn?.addEventListener('click', async () => {
    const emailToCopy = emailElement?.textContent?.trim();
    if (!emailToCopy) return;

    try {
      if (navigator.clipboard && window.isSecureContext) {
        await navigator.clipboard.writeText(emailToCopy);
      } else {
        // Fallback for non-secure contexts
        const tempTextArea = document.createElement('textarea');
        tempTextArea.value = emailToCopy;
        tempTextArea.style.position = 'fixed';
        tempTextArea.style.left = '-999999px';
        document.body.appendChild(tempTextArea);
        tempTextArea.focus();
        tempTextArea.select();
        document.execCommand('copy');
        document.body.removeChild(tempTextArea);
      }

      showToast('Email copied to clipboard! 📋');

      // Visual button feedback
      const originalText = copyBtn.textContent;
      copyBtn.textContent = 'Copied! ✓';
      copyBtn.style.borderColor = 'var(--success)';
      copyBtn.style.color = 'var(--success)';

      setTimeout(() => {
        copyBtn.textContent = originalText;
        copyBtn.style.borderColor = '';
        copyBtn.style.color = '';
      }, 2200);

    } catch (err) {
      console.error('Failed to copy email:', err);
      showToast('Unable to copy automatically. Please copy manually.');
    }
  });

  function showToast(msg) {
    if (!toast) return;
    if (toastMessage) toastMessage.textContent = msg;

    toast.classList.add('show');
    clearTimeout(toastTimer);

    toastTimer = setTimeout(() => {
      toast.classList.remove('show');
    }, 3000);
  }
}

/**
 * 5. PROJECT CATEGORY FILTER
 */
function initProjectFilter() {
  const filterPills = document.querySelectorAll('.filter-pill');
  const projectCards = document.querySelectorAll('.project-card, .project-card-placeholder');

  filterPills.forEach(pill => {
    pill.addEventListener('click', () => {
      const selectedCategory = pill.getAttribute('data-filter');

      // Update active pill styling
      filterPills.forEach(p => p.classList.remove('active'));
      pill.classList.add('active');

      // Filter project cards
      projectCards.forEach(card => {
        const cardCategories = card.getAttribute('data-categories') || '';
        if (selectedCategory === 'all' || cardCategories.includes(selectedCategory)) {
          card.style.display = '';
        } else {
          card.style.display = 'none';
        }
      });
    });
  });
}

/**
 * 6. COPYRIGHT YEAR
 */
function initCopyrightYear() {
  const yearSpan = document.getElementById('year-span');
  if (yearSpan) {
    yearSpan.textContent = new Date().getFullYear();
  }
}
