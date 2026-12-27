/**
 * ==========================================================================
 * ZEN & WABI-SABI INTERACTIVE ENGINE (zen.js)
 * Interactive Canvas Hero, Lightbox Gallery, Theme, and Smooth Animations
 * ==========================================================================
 */

document.addEventListener('DOMContentLoaded', () => {
  initZenCanvas();
  initThemeSystem();
  initNavigation();
  initScrollAnimations();
  initLightboxGallery();
  initClipboardAndToast();
  initBackToTop();
  initProjectFilters();
});

/**
 * 1. INTERACTIVE CANVAS HERO (Zen Leaf / Particle Physics)
 */
function initZenCanvas() {
  const canvas = document.getElementById('zen-canvas');
  if (!canvas) return;

  const ctx = canvas.getContext('2d');
  let width = (canvas.width = window.innerWidth);
  let height = (canvas.height = window.innerHeight);

  let mouse = { x: width / 2, y: height / 2, radius: 140, isHovering: false };

  window.addEventListener('resize', () => {
    width = canvas.width = window.innerWidth;
    height = canvas.height = window.innerHeight;
  });

  window.addEventListener('mousemove', (e) => {
    const rect = canvas.getBoundingClientRect();
    mouse.x = e.clientX - rect.left;
    mouse.y = e.clientY - rect.top;
    mouse.isHovering = true;
  });

  window.addEventListener('mouseleave', () => {
    mouse.isHovering = false;
  });

  // Particle representation (Floating Zen bamboo / sakura leaves & glowing nodes)
  const particleCount = Math.min(Math.floor((width * height) / 18000), 55);
  const particles = [];

  class ZenParticle {
    constructor() {
      this.reset(true);
    }

    reset(initial = false) {
      this.x = Math.random() * width;
      this.y = initial ? Math.random() * height : -20;
      this.size = Math.random() * 5 + 3;
      this.speedX = Math.random() * 0.8 - 0.4;
      this.speedY = Math.random() * 0.9 + 0.4;
      this.angle = Math.random() * Math.PI * 2;
      this.spin = (Math.random() - 0.5) * 0.02;
      this.opacity = Math.random() * 0.5 + 0.2;
      this.isLeaf = Math.random() > 0.4;
      // Emerald or soft forest hue
      this.hue = Math.random() > 0.5 ? '16, 185, 129' : '6, 78, 59';
    }

    update() {
      this.x += this.speedX + Math.sin(this.angle) * 0.5;
      this.y += this.speedY;
      this.angle += this.spin;

      // Mouse interactivity (gentle wind deflection)
      if (mouse.isHovering) {
        const dx = mouse.x - this.x;
        const dy = mouse.y - this.y;
        const dist = Math.sqrt(dx * dx + dy * dy);

        if (dist < mouse.radius) {
          const force = (mouse.radius - dist) / mouse.radius;
          this.x -= (dx / dist) * force * 3;
          this.y -= (dy / dist) * force * 3;
        }
      }

      if (this.y > height + 20 || this.x < -30 || this.x > width + 30) {
        this.reset(false);
      }
    }

    draw() {
      ctx.save();
      ctx.translate(this.x, this.y);
      ctx.rotate(this.angle);

      if (this.isLeaf) {
        // Draw elegant organic leaf shape
        ctx.beginPath();
        ctx.ellipse(0, 0, this.size * 2, this.size * 0.8, 0, 0, Math.PI * 2);
        ctx.fillStyle = `rgba(${this.hue}, ${this.opacity})`;
        ctx.fill();
      } else {
        // Glowing circular energy node
        ctx.beginPath();
        ctx.arc(0, 0, this.size * 0.6, 0, Math.PI * 2);
        ctx.fillStyle = `rgba(${this.hue}, ${this.opacity * 1.2})`;
        ctx.shadowBlur = 8;
        ctx.shadowColor = `rgba(${this.hue}, 0.5)`;
        ctx.fill();
      }

      ctx.restore();
    }
  }

  for (let i = 0; i < particleCount; i++) {
    particles.push(new ZenParticle());
  }

  // Draw subtle connecting energetic lines between near nodes
  function connectParticles() {
    for (let a = 0; a < particles.length; a++) {
      for (let b = a + 1; b < particles.length; b++) {
        const dx = particles[a].x - particles[b].x;
        const dy = particles[a].y - particles[b].y;
        const dist = Math.sqrt(dx * dx + dy * dy);

        if (dist < 110) {
          const alpha = (1 - dist / 110) * 0.15;
          ctx.beginPath();
          ctx.moveTo(particles[a].x, particles[a].y);
          ctx.lineTo(particles[b].x, particles[b].y);
          ctx.strokeStyle = `rgba(16, 185, 129, ${alpha})`;
          ctx.lineWidth = 0.75;
          ctx.stroke();
        }
      }
    }
  }

  function animate() {
    ctx.clearRect(0, 0, width, height);
    connectParticles();
    particles.forEach((p) => {
      p.update();
      p.draw();
    });
    requestAnimationFrame(animate);
  }

  animate();
}

/**
 * 2. THEME CONTROLLER (Dark / Light Wabi-Sabi)
 */
function initThemeSystem() {
  const themeToggleButtons = document.querySelectorAll('.theme-toggle-btn');
  const htmlRoot = document.documentElement;

  const savedTheme = localStorage.getItem('zen_theme') || 'light';
  applyTheme(savedTheme);

  themeToggleButtons.forEach((btn) => {
    btn.addEventListener('click', () => {
      const current = htmlRoot.getAttribute('data-theme') || 'light';
      const next = current === 'dark' ? 'light' : 'dark';
      applyTheme(next);
      localStorage.setItem('zen_theme', next);
    });
  });

  function applyTheme(theme) {
    htmlRoot.setAttribute('data-theme', theme);
    document.querySelectorAll('.theme-icon').forEach((icon) => {
      icon.textContent = theme === 'dark' ? '☼' : '☾';
    });
    themeToggleButtons.forEach((btn) => {
      btn.setAttribute('aria-label', `Switch to ${theme === 'dark' ? 'light' : 'dark'} mode`);
      btn.setAttribute('title', `Switch to ${theme === 'dark' ? 'light' : 'dark'} mode`);
    });
  }
}

/**
 * 3. NAVIGATION & MOBILE DRAWER
 */
function initNavigation() {
  const mobileMenuBtn = document.getElementById('zen-mobile-btn');
  const mobileDrawer = document.getElementById('zen-mobile-drawer');
  const mobileLinks = document.querySelectorAll('.zen-mobile-link');

  mobileMenuBtn?.addEventListener('click', () => {
    const isOpen = mobileDrawer?.classList.contains('open');
    if (isOpen) {
      closeMenu();
    } else {
      openMenu();
    }
  });

  function openMenu() {
    mobileDrawer?.classList.remove('hidden');
    mobileDrawer?.classList.add('open', 'flex');
    mobileMenuBtn?.setAttribute('aria-expanded', 'true');
    document.body.style.overflow = 'hidden';
  }

  function closeMenu() {
    mobileDrawer?.classList.add('hidden');
    mobileDrawer?.classList.remove('open', 'flex');
    mobileMenuBtn?.setAttribute('aria-expanded', 'false');
    document.body.style.overflow = '';
  }

  mobileLinks.forEach((link) => {
    link.addEventListener('click', () => closeMenu());
  });
}

/**
 * 4. STAGGERED SCROLL-TRIGGERED SLIDE-UP ANIMATIONS
 */
function initScrollAnimations() {
  const elements = document.querySelectorAll('.slide-up');
  if ('IntersectionObserver' in window && elements.length > 0) {
    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            entry.target.classList.add('is-visible');
            observer.unobserve(entry.target);
          }
        });
      },
      { threshold: 0.08, rootMargin: '0px 0px -40px 0px' }
    );

    elements.forEach((el) => observer.observe(el));
  } else {
    elements.forEach((el) => el.classList.add('is-visible'));
  }
}

/**
 * 5. IMAGE LIGHTBOX GALLERY MODAL
 */
function initLightboxGallery() {
  const lightboxTriggers = document.querySelectorAll('[data-lightbox-src]');
  const modal = document.getElementById('zen-lightbox-modal');
  const modalImg = document.getElementById('lightbox-img');
  const modalTitle = document.getElementById('lightbox-title');
  const closeBtn = document.getElementById('lightbox-close-btn');

  if (!modal || !modalImg) return;

  lightboxTriggers.forEach((trigger) => {
    trigger.addEventListener('click', (e) => {
      e.preventDefault();
      const src = trigger.getAttribute('data-lightbox-src');
      const title = trigger.getAttribute('data-lightbox-title') || 'Project Preview';
      modalImg.src = src;
      modalImg.alt = title;
      if (modalTitle) modalTitle.textContent = title;
      modal.classList.add('active');
      document.body.style.overflow = 'hidden';
    });
  });

  function closeLightbox() {
    modal.classList.remove('active');
    document.body.style.overflow = '';
  }

  closeBtn?.addEventListener('click', closeLightbox);
  modal.addEventListener('click', (e) => {
    if (e.target === modal) closeLightbox();
  });

  window.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && modal.classList.contains('active')) {
      closeLightbox();
    }
  });
}

/**
 * 6. 1-CLICK CLIPBOARD COPY & TOAST
 */
function initClipboardAndToast() {
  const copyButtons = document.querySelectorAll('.copy-email-btn');
  const toast = document.getElementById('zen-toast');
  const toastMsg = document.getElementById('zen-toast-message');
  let timer;

  copyButtons.forEach((btn) => {
    btn.addEventListener('click', async () => {
      const email = btn.getAttribute('data-email') || 'anirudhsriramulu92@gmail.com';
      try {
        if (navigator.clipboard && window.isSecureContext) {
          await navigator.clipboard.writeText(email);
        } else {
          const textArea = document.createElement('textarea');
          textArea.value = email;
          textArea.style.position = 'fixed';
          textArea.style.left = '-999999px';
          document.body.appendChild(textArea);
          textArea.focus();
          textArea.select();
          document.execCommand('copy');
          document.body.removeChild(textArea);
        }

        showToast('Email copied to clipboard! 📋');

        const span = btn.querySelector('.btn-text');
        if (span) {
          const original = span.textContent;
          span.textContent = 'Copied! ✓';
          setTimeout(() => {
            span.textContent = original;
          }, 2000);
        }
      } catch (e) {
        showToast('Direct email: anirudhsriramulu92@gmail.com');
      }
    });
  });

  function showToast(msg) {
    if (!toast) return;
    if (toastMsg) toastMsg.textContent = msg;
    toast.classList.add('show');
    clearTimeout(timer);
    timer = setTimeout(() => {
      toast.classList.remove('show');
    }, 3000);
  }
}

/**
 * 7. BACK TO TOP BUTTON
 */
function initBackToTop() {
  const backToTopBtn = document.getElementById('zen-back-to-top');
  if (!backToTopBtn) return;

  window.addEventListener('scroll', () => {
    if (window.scrollY > 400) {
      backToTopBtn.classList.add('show');
    } else {
      backToTopBtn.classList.remove('show');
    }
  });

  backToTopBtn.addEventListener('click', () => {
    window.scrollTo({ top: 0, behavior: 'smooth' });
  });
}

/**
 * 8. DYNAMIC PROJECT CATEGORY FILTER
 */
function initProjectFilters() {
  const filterButtons = document.querySelectorAll('.zen-filter-btn');
  const projectCards = document.querySelectorAll('.zen-project-item');

  if (filterButtons.length === 0 || projectCards.length === 0) return;

  filterButtons.forEach((btn) => {
    btn.addEventListener('click', () => {
      const category = btn.getAttribute('data-filter') || 'all';

      filterButtons.forEach((b) => {
        b.classList.remove('bg-emerald-600', 'text-white', 'border-emerald-600');
        b.classList.add('bg-stone-100', 'text-stone-700', 'border-stone-200');
      });

      btn.classList.add('bg-emerald-600', 'text-white', 'border-emerald-600');
      btn.classList.remove('bg-stone-100', 'text-stone-700', 'border-stone-200');

      projectCards.forEach((card) => {
        const itemCategories = card.getAttribute('data-categories') || '';
        if (category === 'all' || itemCategories.includes(category)) {
          card.style.display = '';
          card.classList.add('slide-up', 'is-visible');
        } else {
          card.style.display = 'none';
        }
      });
    });
  });
}
