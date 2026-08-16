#!/usr/bin/env python3
"""
=============================================================================
PORTFOLIO DATA SYNC & RESUME UPDATE ENGINE (sync_data.py)
=============================================================================
This script synchronizes data/portfolio-data.json with index.html in 1 second.
- Updates without touching HTML or CSS
- Automatically archives previous states in data/history/
- Keeps zero dependencies (pure Python standard library)
=============================================================================
"""

import json
import os
import shutil
from datetime import datetime

DATA_PATH = os.path.join("data", "portfolio-data.json")
HTML_PATH = "index.html"
HISTORY_DIR = os.path.join("data", "history")

def load_data():
    if not os.path.exists(DATA_PATH):
        raise FileNotFoundError(f"Data file not found at {DATA_PATH}")
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        return json.load(f)

def archive_current_state():
    os.makedirs(HISTORY_DIR, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    if os.path.exists(DATA_PATH):
        shutil.copy(DATA_PATH, os.path.join(HISTORY_DIR, f"portfolio-data_{timestamp}.json"))
    if os.path.exists(HTML_PATH):
        shutil.copy(HTML_PATH, os.path.join(HISTORY_DIR, f"index_{timestamp}.html"))

def build_projects_html(projects):
    cards = []
    for p in projects:
        live_class = " featured-live" if p.get("isLive") else ""
        badge_overlay = ""
        if p.get("isLive"):
            badge_overlay = f"""
              <div class="media-badge-overlay">
                <span class="live-indicator-pill">
                  <span class="live-dot-pulse"></span>
                  <span>{p.get('liveBadgeText', 'LIVE IN PRODUCTION')}</span>
                </span>
              </div>"""

        tags_html = "\n".join([f'                  <span class="tech-tag">{tag}</span>' for tag in p.get("tags", [])])
        
        primary_btn_class = "btn-live-prominent" if p.get("isLive") else "btn-primary"
        aux_link = ""
        if p.get("auxLinkUrl"):
            aux_link = f"""
                <a href="{p['auxLinkUrl']}" class="project-aux-link" target="_blank" rel="noopener noreferrer">
                  <span>{p['auxLinkText']}</span>
                  <span aria-hidden="true">↗</span>
                </a>"""
        elif p.get("auxLinkText"):
            aux_link = f"""
                <span class="project-aux-link">{p['auxLinkText']}</span>"""

        card_html = f"""          <!-- Project Card: {p.get('title')} -->
          <article class="project-card{live_class}" data-categories="{p.get('categories', 'all')}">
            <div class="project-media">{badge_overlay}
              <img src="{p.get('image')}" alt="{p.get('title')} preview screenshot" loading="lazy" decoding="async" width="800" height="500" />
            </div>
            <div class="project-body">
              <div class="project-main-info">
                <div class="project-tags">
{tags_html}
                </div>
                <h3 class="project-heading">{p.get('title')}</h3>
                <p class="project-summary">{p.get('summary')}</p>
                <div class="project-key-metric">
                  {p.get('keyMetric')}
                </div>
              </div>

              <div class="project-actions-group">
                <div class="project-buttons-row">
                  <a href="{p.get('primaryBtnLink')}" class="btn {primary_btn_class}" target="_blank" rel="noopener noreferrer">
                    <span>{p.get('primaryBtnText')}</span>
                    <span aria-hidden="true">↗</span>
                  </a>
                  <a href="{p.get('secondaryBtnLink')}" class="btn btn-secondary" target="_blank" rel="noopener noreferrer">
                    <span>{p.get('secondaryBtnText')}</span>
                    <span aria-hidden="true">↗</span>
                  </a>
                </div>{aux_link}
              </div>
            </div>
          </article>"""
        cards.append(card_html)

    return "\n\n".join(cards)

def build_skills_html(skills_dict):
    cards = []
    for domain, items in skills_dict.items():
        chips_html = "\n".join([f'              <span class="skill-chip">{item}</span>' for item in items])
        card = f"""          <!-- Domain: {domain} -->
          <div class="skill-domain-card">
            <h3 class="skill-domain-title">
              <span aria-hidden="true">◈</span>
              <span>{domain}</span>
            </h3>
            <div class="skill-chips-group">
{chips_html}
            </div>
          </div>"""
        cards.append(card)
    return "\n\n".join(cards)

def build_experience_html(experience_list):
    entries = []
    for exp in experience_list:
        bullets_html = "\n".join([f'              <li>{b}</li>' for b in exp.get("bullets", [])])
        entry = f"""          <!-- Role: {exp.get('company')} -->
          <div class="timeline-entry">
            <div class="timeline-node"></div>
            <div class="timeline-header">
              <h3 class="timeline-role-title">{exp.get('role')}</h3>
              <time class="timeline-period">{exp.get('period')}</time>
            </div>
            <p class="timeline-company-name">{exp.get('company')}</p>
            <ul class="timeline-details">
{bullets_html}
            </ul>
          </div>"""
        entries.append(entry)
    return "\n\n".join(entries)

def build_education_html(education_list, publications_list, certs_list, achievements_list):
    edu_cards = []
    for edu in education_list:
        card = f"""          <!-- {edu.get('degree')} -->
          <div class="education-card">
            <div>
              <div class="education-header">
                <h3 class="education-degree">{edu.get('degree')}</h3>
                <span class="grade-badge">{edu.get('grade')}</span>
              </div>
              <p class="education-institution">{edu.get('institution')}</p>
              <p class="education-year">{edu.get('period')}</p>
            </div>
            <div class="education-coursework">
              <p>{edu.get('coursework')}</p>
            </div>
          </div>"""
        edu_cards.append(card)
    
    edu_html = "\n\n".join(edu_cards)

    pub_cards = []
    for pub in publications_list:
        pub_card = f"""        <!-- Research Publication Spotlight -->
        <div class="publication-card" style="margin-top: 2rem;">
          <div class="pub-badge-row">
            <span class="pub-badge">{pub.get('badge')}</span>
            <span class="pub-year">{pub.get('year')}</span>
          </div>
          <h3 class="pub-title">{pub.get('title')}</h3>
          <p class="pub-journal">{pub.get('journal')}</p>
          <p class="pub-description">{pub.get('description')}</p>
        </div>"""
        pub_cards.append(pub_card)

    cert_html = ""
    if certs_list:
        c_cards = []
        for c in certs_list:
            c_cards.append(f"""          <div class="certification-card">
            <span class="cert-issuer">{c.get('issuer')}</span>
            <h4 class="cert-title">{c.get('title')}</h4>
            <span class="cert-tag">{c.get('tag')}</span>
          </div>""")
        cert_html = f"""        <!-- Industry Certifications -->
        <div style="margin-top: 2rem;">
          <p class="section-tagline">Industry Credentials</p>
          <h3 class="section-title" style="font-size: var(--text-lg); margin-bottom: 0.75rem;">Certifications</h3>
          <div class="certifications-grid">
{chr(10).join(c_cards)}
          </div>
        </div>"""

    ach_html = ""
    if achievements_list:
        a_cards = []
        for a in achievements_list:
            a_cards.append(f"""          <div class="achievement-card">
            <div class="achievement-icon" aria-hidden="true">✦</div>
            <div class="achievement-content">
              <h4>{a.get('title')}</h4>
              <p>{a.get('desc')}</p>
            </div>
          </div>""")
        ach_html = f"""        <!-- Honors & Hackathons -->
        <div style="margin-top: 2rem;">
          <p class="section-tagline">Recognition &amp; Hackathons</p>
          <h3 class="section-title" style="font-size: var(--text-lg); margin-bottom: 0.75rem;">Honors &amp; Camps</h3>
          <div class="achievements-grid">
{chr(10).join(a_cards)}
          </div>
        </div>"""

    return edu_html, "\n\n".join(pub_cards), cert_html, ach_html

def generate_index_html(data):
    p = data["profile"]
    stats = data["stats"]
    about = data["about"]
    
    stats_html = "\n".join([f"""          <div class="stat-item">
            <span class="stat-value">{s['value']}</span>
            <span class="stat-label">{s['label']}</span>
          </div>""" for s in stats])

    bio_paragraphs = "\n".join([f"            <p>{p_text}</p>" for p_text in about["bioParagraphs"]])
    about_chips = "\n".join([f'              <span class="chip">{c}</span>' for c in about["chips"]])

    projects_html = build_projects_html(data["projects"])
    skills_html = build_skills_html(data["skills"])
    experience_html = build_experience_html(data["experience"])
    education_html, pub_html, cert_html, ach_html = build_education_html(
        data["education"], 
        data.get("publications", []),
        data.get("certifications", []),
        data.get("achievements", [])
    )

    html = f"""<!DOCTYPE html>
<html lang="en" data-theme="dark">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />

  <!-- Security Best Practices & Hardening -->
  <meta http-equiv="Content-Security-Policy" content="default-src 'self'; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; font-src 'self' https://fonts.gstatic.com; img-src 'self' data: https:; script-src 'self' 'unsafe-inline'; connect-src 'self';" />
  <meta http-equiv="X-Content-Type-Options" content="nosniff" />
  <meta name="referrer" content="strict-origin-when-cross-origin" />

  <!-- Primary SEO Metadata -->
  <title>{p['shortName']} | {p['title']}</title>
  <meta name="description" content="Portfolio of {p['shortName']}, an {p['title']} building intelligent applications, scalable backends with FastAPI &amp; PostgreSQL, and trustworthy AI systems." />
  <meta name="author" content="{p['name']}" />
  <link rel="canonical" href="{p['github']}/" />

  <!-- Open Graph / Facebook / LinkedIn -->
  <meta property="og:type" content="website" />
  <meta property="og:url" content="{p['github']}/" />
  <meta property="og:title" content="{p['shortName']} | {p['title']}" />
  <meta property="og:description" content="{p['positioning']}" />
  <meta property="og:image" content="{p['avatarPath']}" />

  <!-- Twitter / X Card -->
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="{p['shortName']} | {p['title']}" />
  <meta name="twitter:description" content="{p['positioning']}" />
  <meta name="twitter:image" content="{p['avatarPath']}" />

  <!-- Favicon -->
  <link rel="icon" type="image/svg+xml" href="assets/images/favicon.svg" />

  <!-- Preconnect to Google Fonts -->
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;600&family=Plus+Jakarta+Sans:wght@600;700;800&display=swap" rel="stylesheet" />

  <!-- Stylesheets -->
  <link rel="stylesheet" href="css/tokens.css" />
  <link rel="stylesheet" href="css/main.css" />

  <!-- Schema.org Structured Data -->
  <script type="application/ld+json">
  {{
    "@context": "https://schema.org",
    "@type": "Person",
    "name": "{p['name']}",
    "alternateName": "{p['shortName']}",
    "jobTitle": "{p['title']}",
    "url": "{p['github']}/",
    "email": "{p['email']}",
    "address": {{
      "@type": "PostalAddress",
      "addressLocality": "Hyderabad",
      "addressRegion": "Telangana",
      "addressCountry": "India"
    }},
    "alumniOf": "ACE Engineering College",
    "sameAs": [
      "{p['github']}",
      "{p['linkedin']}"
    ]
  }}
  </script>
</head>
<body>
  <!-- Accessibility Skip Link -->
  <a href="#main-content" class="skip-to-content">Skip to content</a>

  <!-- Site Navigation Header -->
  <header class="site-header" role="banner">
    <div class="container header-inner">
      <a href="#" class="brand-logo" aria-label="{p['shortName']} Homepage">
        <span class="brand-badge">{p['initials']}</span>
        <span>{p['shortName'].upper()}</span>
      </a>

      <!-- Desktop Navigation Links -->
      <nav class="nav-desktop" aria-label="Main Navigation">
        <ul class="nav-list">
          <li><a href="#about" class="nav-link">About</a></li>
          <li><a href="#work" class="nav-link">Projects</a></li>
          <li><a href="#skills" class="nav-link">Skills</a></li>
          <li><a href="#experience" class="nav-link">Experience</a></li>
          <li><a href="#education" class="nav-link">Education</a></li>
          <li><a href="#contact" class="nav-link">Contact</a></li>
        </ul>
      </nav>

      <!-- Action Buttons -->
      <div class="header-actions">
        <button id="theme-toggle" type="button" class="btn-icon" aria-label="Toggle color theme" title="Toggle color theme">
          <span id="theme-icon" class="theme-icon" aria-hidden="true">☼</span>
        </button>

        <a href="{p['resumePath']}" class="btn btn-primary" target="_blank" rel="noopener noreferrer" title="View PDF Resume">
          <span>Resume</span>
          <span aria-hidden="true">↗</span>
        </a>

        <!-- Mobile Drawer Hamburger Trigger -->
        <button id="mobile-menu-btn" type="button" class="btn-icon mobile-menu-btn" aria-expanded="false" aria-label="Open navigation menu" title="Open navigation menu">
          <span aria-hidden="true">☰</span>
        </button>
      </div>
    </div>
  </header>

  <!-- Mobile Navigation Drawer -->
  <nav id="mobile-nav-drawer" class="mobile-nav-drawer" aria-label="Mobile Navigation">
    <a href="#about" class="mobile-nav-link">About</a>
    <a href="#work" class="mobile-nav-link">Projects</a>
    <a href="#skills" class="mobile-nav-link">Skills</a>
    <a href="#experience" class="mobile-nav-link">Experience</a>
    <a href="#education" class="mobile-nav-link">Education</a>
    <a href="#contact" class="mobile-nav-link">Contact</a>
    <a href="{p['resumePath']}" class="btn btn-primary" target="_blank" rel="noopener noreferrer" style="margin-top: 1rem;">View Resume ↗</a>
  </nav>

  <!-- Main Content Container -->
  <main id="main-content">
    <!-- Hero Section (30-Second Recruiter Hook) -->
    <section class="section hero-section reveal-on-scroll" aria-labelledby="hero-heading">
      <div class="container">
        <div class="status-pill">
          <span class="status-dot"></span>
          <span>{p['status']}</span>
        </div>

        <h1 id="hero-heading" class="hero-title">
          Hi, I'm {p['shortName']}.<br />
          {p['title']}.
        </h1>

        <p class="hero-subtitle">
          {p['positioning']}
        </p>

        <div class="hero-cta-group">
          <a href="#work" class="btn btn-primary">
            <span>View Projects</span>
            <span aria-hidden="true">↓</span>
          </a>
          <a href="{p['resumePath']}" class="btn btn-secondary" target="_blank" rel="noopener noreferrer">
            <span>Download Resume</span>
            <span aria-hidden="true">↗</span>
          </a>
        </div>

        <!-- Quick Proof Links & Metrics -->
        <div class="hero-stats-row">
{stats_html}
        </div>
      </div>
    </section>

    <hr class="section-divider" />

    <!-- About Section -->
    <section id="about" class="section about-section reveal-on-scroll" aria-labelledby="about-heading">
      <div class="container">
        <div class="about-split-layout">
          <div class="about-photo-card">
            <picture>
              <source srcset="{p['avatarPath']}" type="image/webp" />
              <img src="{p['avatarFallback']}" alt="{p['name']} - {p['title']}" class="about-photo" loading="lazy" decoding="async" width="340" height="425" />
            </picture>
          </div>
          <div class="about-bio-content">
            <p class="section-tagline">About Me</p>
            <h2 id="about-heading" class="section-title">Who I am &amp; what I engineer.</h2>
{bio_paragraphs}
            <div class="skills-chips" style="margin-top: 1.5rem;">
{about_chips}
            </div>
          </div>
        </div>
      </div>
    </section>

    <hr class="section-divider" />

    <!-- Featured Projects Section -->
    <section id="work" class="section work-section reveal-on-scroll" aria-labelledby="work-heading">
      <div class="container">
        <div class="section-header">
          <p class="section-tagline">Engineered Systems &amp; Live Applications</p>
          <h2 id="work-heading" class="section-title">Featured Projects</h2>
          <p class="section-subtitle">Real-world applications showcasing AI matching, quantum simulations, full-stack architecture, and trustworthy memory governance.</p>
        </div>

        <!-- Filter Bar -->
        <div class="projects-filter-bar" role="tablist" aria-label="Filter projects">
          <button class="filter-pill active" data-filter="all">All Projects</button>
          <button class="filter-pill" data-filter="live">🟢 Live Deployed (1)</button>
          <button class="filter-pill" data-filter="ai">AI / ML &amp; LLMs</button>
          <button class="filter-pill" data-filter="backend">Backend &amp; APIs</button>
          <button class="filter-pill" data-filter="research">Research &amp; Quantum</button>
        </div>

        <!-- Responsive Card Grid -->
        <div class="projects-grid">
{projects_html}
        </div>
      </div>
    </section>

    <hr class="section-divider" />

    <!-- Skills Section -->
    <section id="skills" class="section skills-section reveal-on-scroll" aria-labelledby="skills-heading">
      <div class="container">
        <div class="section-header">
          <p class="section-tagline">Technical Stack</p>
          <h2 id="skills-heading" class="section-title">Skills &amp; Technologies</h2>
          <p class="section-subtitle">Categorized technologies I use for production development and interviews.</p>
        </div>

        <div class="skills-grid">
{skills_html}
        </div>
      </div>
    </section>

    <hr class="section-divider" />

    <!-- Work Experience Section -->
    <section id="experience" class="section experience-section reveal-on-scroll" aria-labelledby="experience-heading">
      <div class="container">
        <div class="section-header">
          <p class="section-tagline">Industry Experience</p>
          <h2 id="experience-heading" class="section-title">Work Experience</h2>
          <p class="section-subtitle">Real-world production engineering with microservices, JWT security, and API optimization.</p>
        </div>

        <div class="timeline-track">
{experience_html}
        </div>
      </div>
    </section>

    <hr class="section-divider" />

    <!-- Education & Research Section -->
    <section id="education" class="section education-section reveal-on-scroll" aria-labelledby="education-heading">
      <div class="container">
        <div class="section-header">
          <p class="section-tagline">Academic Foundation &amp; Credentials</p>
          <h2 id="education-heading" class="section-title">Education &amp; Credentials</h2>
          <p class="section-subtitle">Academic degrees, industry certifications, published research, and hackathons.</p>
        </div>

        <div class="education-grid">
{education_html}
        </div>

{pub_html}

{cert_html}

{ach_html}
      </div>
    </section>

    <hr class="section-divider" />

    <!-- Contact Section -->
    <section id="contact" class="section contact-section reveal-on-scroll" aria-labelledby="contact-heading">
      <div class="container">
        <div class="contact-card-wrapper">
          <h2 id="contact-heading" class="contact-headline">Let's build something useful.</h2>
          <p class="contact-lead">
            Interested in working together or hiring for SDE &amp; AI/ML engineering roles? Reach out directly—my inbox is always open.
          </p>

          <div class="clipboard-interactive-box">
            <span id="email-address-text" class="clipboard-text">{p['email']}</span>
            <button id="copy-email-btn" type="button" class="btn btn-secondary" aria-label="Copy email address to clipboard" title="Copy email address">
              <span>Copy Email</span>
              <span aria-hidden="true">📋</span>
            </button>
          </div>

          <div class="social-links-bar">
            <a href="mailto:{p['email']}" class="social-pill-link" title="Send email">
              <span>Email Me</span>
              <span aria-hidden="true">✉</span>
            </a>
            <a href="{p['linkedin']}" target="_blank" rel="noopener noreferrer" class="social-pill-link" title="LinkedIn Profile">
              <span>LinkedIn</span>
              <span aria-hidden="true">↗</span>
            </a>
            <a href="{p['github']}" target="_blank" rel="noopener noreferrer" class="social-pill-link" title="GitHub Profile">
              <span>GitHub</span>
              <span aria-hidden="true">↗</span>
            </a>
            <a href="{p['leetcode']}" target="_blank" rel="noopener noreferrer" class="social-pill-link" title="LeetCode Profile">
              <span>LeetCode</span>
              <span aria-hidden="true">↗</span>
            </a>
            <a href="{p.get('codeforces', 'https://codeforces.com')}" target="_blank" rel="noopener noreferrer" class="social-pill-link" title="Codeforces Profile">
              <span>Codeforces</span>
              <span aria-hidden="true">↗</span>
            </a>
            <a href="{p.get('codechef', 'https://codechef.com')}" target="_blank" rel="noopener noreferrer" class="social-pill-link" title="CodeChef Profile">
              <span>CodeChef</span>
              <span aria-hidden="true">↗</span>
            </a>
            <a href="{p.get('hackerrank', 'https://hackerrank.com')}" target="_blank" rel="noopener noreferrer" class="social-pill-link" title="HackerRank Profile">
              <span>HackerRank</span>
              <span aria-hidden="true">↗</span>
            </a>
          </div>
        </div>
      </div>
    </section>
  </main>

  <!-- Visual Toast Feedback -->
  <div id="toast-notice" class="toast-notice" role="status" aria-live="polite">
    <span aria-hidden="true">✓</span>
    <span id="toast-message">Copied to clipboard!</span>
  </div>

  <!-- Site Footer -->
  <footer class="site-footer" role="contentinfo">
    <div class="container footer-inner">
      <p>© <span id="year-span">2026</span> {p['shortName']}. Built with semantic HTML, modern CSS &amp; privacy-first principles.</p>
      <p>{p['location']} • Semantic HTML • Keyboard-friendly • Privacy-first</p>
    </div>
  </footer>

  <!-- Controller Script -->
  <script src="js/main.js"></script>
</body>
</html>"""
    return html

def sync():
    import sys
    if hasattr(sys.stdout, 'reconfigure'):
        try:
            sys.stdout.reconfigure(encoding='utf-8')
        except Exception:
            pass
    archive_current_state()
    data = load_data()
    html_content = generate_index_html(data)
    with open(HTML_PATH, "w", encoding="utf-8") as f:
        f.write(html_content)
    print("[SUCCESS] Synchronized data/portfolio-data.json -> index.html")
    print(f"[BACKUP] Archived backup created in {HISTORY_DIR}/")

if __name__ == "__main__":
    sync()
