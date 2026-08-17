#!/usr/bin/env python3
"""
=============================================================================
PORTFOLIO DATA SYNC & RESUME UPDATE ENGINE (sync_data.py)
Stimulus Template Edition with Complete Responsive Layout & Dynamic JSON Source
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
        
        primary_btn_class = "btn-live-prominent" if p.get("isLive") else "btn-success"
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

def build_experience_media_html(experience_list):
    entries = []
    for exp in experience_list:
        bullets_html = "\n".join([f'                    <li>{b}</li>' for b in exp.get("bullets", [])])
        entry = f"""              <div class="stimulus-media">
                <div class="media-icon" aria-hidden="true">💻</div>
                <div class="media-body">
                  <h3 class="media-heading">{exp.get('role')} <small>{exp.get('period')}</small></h3>
                  <p class="color-yellow" style="font-weight: 600; margin-bottom: 0.35rem;">{exp.get('company')}</p>
                  <ul>
{bullets_html}
                  </ul>
                </div>
              </div>"""
        entries.append(entry)
    return "\n\n".join(entries)

def build_education_media_html(education_list):
    entries = []
    for edu in education_list:
        entry = f"""              <div class="stimulus-media">
                <div class="media-icon" aria-hidden="true">🎓</div>
                <div class="media-body">
                  <h3 class="media-heading">{edu.get('degree')} <small>{edu.get('grade')}</small></h3>
                  <p class="color-yellow" style="font-weight: 600; margin-bottom: 0.25rem;">{edu.get('institution')} ({edu.get('period')})</p>
                  <p>{edu.get('coursework')}</p>
                </div>
              </div>"""
        entries.append(entry)
    return "\n\n".join(entries)

def build_certifications_media_html(certs_list):
    if not certs_list:
        return ""
    entries = []
    for c in certs_list:
        entry = f"""              <div class="stimulus-media">
                <div class="media-icon" aria-hidden="true">📜</div>
                <div class="media-body">
                  <h3 class="media-heading">{c.get('title')}</h3>
                  <p class="color-yellow" style="font-weight: 600; margin-bottom: 0.2rem;">{c.get('issuer')}</p>
                  <p class="cert-tag">{c.get('tag')}</p>
                </div>
              </div>"""
        entries.append(entry)
    return "\n\n".join(entries)

def generate_index_html(data):
    p = data["profile"]
    stats = data["stats"]
    about = data["about"]
    
    stats_html = "\n".join([f"""              <div class="stat-item">
                <span class="stat-value">{s['value']}</span>
                <span class="stat-label">{s['label']}</span>
              </div>""" for s in stats])

    bio_paragraphs = "\n".join([f"            <p>{p_text}</p>" for p_text in about["bioParagraphs"]])

    projects_html = build_projects_html(data["projects"])
    skills_html = build_skills_html(data["skills"])
    experience_media_html = build_experience_media_html(data["experience"])
    education_media_html = build_education_media_html(data["education"])
    certifications_media_html = build_certifications_media_html(data.get("certifications", []))

    # Research publication spotlight
    pub = data.get("publications", [{}])[0] if data.get("publications") else {}
    pub_html = f"""        <!-- Research Publication Spotlight -->
        <div class="publication-card" style="background-color: var(--bg-surface); border: 1px solid var(--border-medium); border-left: 4px solid var(--stimulus-yellow); border-radius: var(--radius-md); padding: 1.5rem; margin-top: 2rem;">
          <div style="display: flex; gap: 0.75rem; align-items: center; margin-bottom: 0.5rem; flex-wrap: wrap;">
            <span class="tech-tag" style="background-color: var(--stimulus-yellow); color: #121212; font-weight: 700;">{pub.get('badge', 'Published Research')}</span>
            <span style="font-size: 0.75rem; color: var(--text-muted);">{pub.get('year', 'IJSREM 2026')}</span>
          </div>
          <h3 style="font-family: var(--font-display); font-size: 1.1rem; font-weight: 700; color: var(--text-primary); margin-bottom: 0.35rem;">{pub.get('title', '')}</h3>
          <p class="color-yellow" style="font-size: 0.825rem; font-weight: 600; margin-bottom: 0.35rem;">{pub.get('journal', '')}</p>
          <p style="font-size: 0.8rem; color: var(--text-secondary); line-height: 1.5;">{pub.get('description', '')}</p>
        </div>"""

    # Honors & Hackathons list
    achievements = data.get("achievements", [])
    ach_items = "\n".join([f"""            <div class="certification-card">
              <span class="cert-issuer">HONORS &amp; HACKATHONS</span>
              <h4 class="cert-title">{a.get('title')}</h4>
              <span class="cert-tag">{a.get('desc')}</span>
            </div>""" for a in achievements])

    html = f"""<!DOCTYPE html>
<html lang="en" data-theme="dark">
<head>
  <meta charset="UTF-8" />
  <meta http-equiv="X-UA-Compatible" content="IE=Edge" />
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

  <!-- Favicon Icons -->
  <link rel="icon" type="image/svg+xml" href="assets/images/favicon.svg" />
  <link rel="icon" type="image/png" sizes="32x32" href="assets/images/favicon-32.png" />
  <link rel="icon" type="image/png" sizes="64x64" href="assets/images/favicon.png" />
  <link rel="apple-touch-icon" sizes="192x192" href="assets/images/apple-touch-icon.png" />

  <!-- Preconnect to Google Fonts (Source Sans Pro & Plus Jakarta Sans) -->
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@600;700;800&family=Source+Sans+Pro:ital,wght@0,300;0,400;0,600;0,700;1,400&family=JetBrains+Mono:wght@400;500;600&display=swap" rel="stylesheet" />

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
<body data-spy="scroll" data-target=".navbar-collapse" data-offset="50">

  <!-- Accessibility Skip Link -->
  <a href="#main-content" class="skip-to-content">Skip to content</a>

  <!-- Navigation Section (Stimulus custom-navbar) -->
  <header class="site-header" role="banner">
    <div class="container header-inner">
      <a href="#home" class="navbar-brand" aria-label="{p['shortName']} Homepage">
        <span>{p['shortName']}<strong>.</strong></span>
      </a>

      <!-- Desktop Navigation Links -->
      <nav class="nav-desktop" aria-label="Main Navigation">
        <ul class="nav-list">
          <li><a href="#home" class="nav-link">Home</a></li>
          <li><a href="#about" class="nav-link">About</a></li>
          <li><a href="#work" class="nav-link">Projects</a></li>
          <li><a href="#skills" class="nav-link">Skills</a></li>
          <li><a href="#experience" class="nav-link">Experiences</a></li>
          <li><a href="#education" class="nav-link">Education</a></li>
          <li><a href="#contact" class="nav-link">Contact</a></li>
        </ul>
      </nav>

      <!-- Action Buttons -->
      <div class="header-actions">
        <button id="theme-toggle" type="button" class="btn-icon" aria-label="Toggle color theme" title="Toggle color theme">
          <span id="theme-icon" class="theme-icon" aria-hidden="true">☼</span>
        </button>

        <a href="{p['resumePath']}" class="btn btn-success" target="_blank" rel="noopener noreferrer" title="View PDF Resume">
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
    <a href="#home" class="mobile-nav-link">Home</a>
    <a href="#about" class="mobile-nav-link">About</a>
    <a href="#work" class="mobile-nav-link">Projects</a>
    <a href="#skills" class="mobile-nav-link">Skills</a>
    <a href="#experience" class="mobile-nav-link">Experiences</a>
    <a href="#education" class="mobile-nav-link">Education</a>
    <a href="#contact" class="mobile-nav-link">Contact</a>
    <a href="{p['resumePath']}" class="btn btn-success" target="_blank" rel="noopener noreferrer" style="margin-top: 1rem;">View Resume ↗</a>
  </nav>

  <!-- Main Content Container -->
  <main id="main-content">
    
    <!-- Home / Hero Section (Stimulus Home Style) -->
    <section id="home" class="section home-section reveal-on-scroll">
      <div class="container">
        <div class="home-row">
          
          <!-- Left: Home Image Card -->
          <div class="home-img-card">
            <picture>
              <source srcset="{p['avatarPath']}" type="image/webp" />
              <img src="{p['avatarFallback']}" alt="{p['name']} - {p['title']}" loading="lazy" decoding="async" width="360" height="450" />
            </picture>
          </div>

          <!-- Right: Home Thumb -->
          <div class="home-thumb">
            <div class="section-title">
              <h4>Welcome to my portfolio</h4>
              <h1>Hello, I am <strong>{p['shortName']}</strong> based in Hyderabad.</h1>
              <p>{p['positioning']}</p>
            </div>

            <div class="home-cta-group">
              <a href="#work" class="btn btn-success">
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

        </div>
      </div>
    </section>

    <hr class="section-divider" />

    <!-- About Section (Stimulus 3-Column Asymmetric Grid) -->
    <section id="about" class="section reveal-on-scroll">
      <div class="container">
        <div class="about-grid">

          <!-- Col 1: Bio Narrative -->
          <div class="about-thumb">
            <div class="section-title">
              <h1>Who I Am</h1>
              <p class="color-yellow">Engineering Scalable AI Systems &amp; Backends</p>
            </div>
{bio_paragraphs}
          </div>

          <!-- Col 2: Architecture Graphic -->
          <div class="about-img-box">
            <img src="assets/images/project-sentinelmem.svg" alt="AI Agent Defense and Memory Governance Architecture" loading="lazy" decoding="async" width="400" height="400" />
          </div>

          <!-- Col 3: Signature Stimulus Yellow Skill Box -->
          <div class="bg-yellow skill-thumb">
            <div class="section-title">
              <h1>My Skills</h1>
              <p>AI / ML • FastAPI • React • System Design</p>
            </div>

            <div class="skills-progress-list">
              <div class="skill-progress-item">
                <strong>Backend Engineering (FastAPI) <span class="pull-right">95%</span></strong>
                <div class="progress">
                  <div class="progress-bar" style="width: 95%;"></div>
                </div>
              </div>

              <div class="skill-progress-item">
                <strong>AI / ML &amp; Agent Governance <span class="pull-right">92%</span></strong>
                <div class="progress">
                  <div class="progress-bar" style="width: 92%;"></div>
                </div>
              </div>

              <div class="skill-progress-item">
                <strong>Full-Stack (React &amp; Next.js) <span class="pull-right">88%</span></strong>
                <div class="progress">
                  <div class="progress-bar" style="width: 88%;"></div>
                </div>
              </div>

              <div class="skill-progress-item">
                <strong>Databases (PostgreSQL / pgvector) <span class="pull-right">90%</span></strong>
                <div class="progress">
                  <div class="progress-bar" style="width: 90%;"></div>
                </div>
              </div>
            </div>
          </div>

        </div>
      </div>
    </section>

    <hr class="section-divider" />

    <!-- Projects Section (Stimulus Service Style Card Grid) -->
    <section id="work" class="section reveal-on-scroll">
      <div class="container">
        <div class="section-title">
          <h1>Featured Projects</h1>
          <p class="color-yellow">Live Deployments, AI Defense &amp; Quantum Computing</p>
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

    <!-- Skills Taxonomy Section -->
    <section id="skills" class="section reveal-on-scroll">
      <div class="container">
        <div class="section-title">
          <h1>Technical Skills</h1>
          <p class="color-yellow">Categorized Competencies &amp; Toolchains</p>
        </div>

        <div class="skills-grid">
{skills_html}
        </div>
      </div>
    </section>

    <hr class="section-divider" />

    <!-- Experience Section (Stimulus Media List) -->
    <section id="experience" class="section reveal-on-scroll">
      <div class="container">
        <div class="stimulus-split-row">
          
          <!-- Visual Preview Box -->
          <div class="about-img-box" style="display: flex; align-items: center; justify-content: center; background-color: var(--bg-surface); border: 1px solid var(--border-subtle); border-radius: var(--radius-md); overflow: hidden;">
            <img src="assets/images/project-mentormesh.svg" alt="Specz.co Full Stack Internship Architecture" loading="lazy" decoding="async" width="600" height="400" />
          </div>

          <!-- Experience Thumb Media -->
          <div class="experience-thumb">
            <div class="section-title">
              <h1>My Experiences</h1>
              <p class="color-yellow">Industry Work &amp; Production Engineering</p>
            </div>

            <div class="media-list">
{experience_media_html}
            </div>
          </div>

        </div>
      </div>
    </section>

    <hr class="section-divider" />

    <!-- Education & Credentials Section (Stimulus Split Media) -->
    <section id="education" class="section reveal-on-scroll">
      <div class="container">
        <div class="stimulus-split-row">
          
          <!-- Education Media List -->
          <div class="education-thumb">
            <div class="section-title">
              <h1>My Education</h1>
              <p class="color-yellow">Academic Degrees &amp; Honors</p>
            </div>

            <div class="media-list">
{education_media_html}
            </div>
          </div>

          <!-- Industry Certifications Media List -->
          <div class="education-thumb">
            <div class="section-title">
              <h1>Certifications</h1>
              <p class="color-yellow">Google &amp; Cisco Credentials</p>
            </div>

            <div class="media-list">
{certifications_media_html}
            </div>
          </div>

        </div>

{pub_html}

        <!-- Honors & Hackathons -->
        <div style="margin-top: 2rem;">
          <div class="section-title" style="margin-bottom: 1rem;">
            <h1 style="font-size: 1.25rem;">Honors &amp; Hackathons</h1>
            <p class="color-yellow">Competitive Events &amp; AI Builder Camps</p>
          </div>
          <div class="certifications-grid">
{ach_items}
          </div>
        </div>

      </div>
    </section>

    <hr class="section-divider" />

    <!-- Quotes Section (Stimulus Parallax Quote) -->
    <section id="quotes" class="quotes-section reveal-on-scroll">
      <div class="container">
        <div class="quotes-icon" aria-hidden="true">★ ★ ★ ★ ★</div>
        <h2 class="quotes-heading">"Passionate about building scalable backend systems, AI-powered applications, and production-ready software solutions."</h2>
        <p class="quotes-author">{p['name']} — {p['title']}</p>
      </div>
    </section>

    <hr class="section-divider" />

    <!-- Contact Section (Stimulus 3-Column Split) -->
    <section id="contact" class="section reveal-on-scroll">
      <div class="container">
        <div class="contact-grid">
          
          <!-- Col 1: Direct Message & 1-Click Clipboard Copy -->
          <div class="contact-form-box">
            <div class="section-title">
              <h1>Say Hello..</h1>
              <p class="color-yellow">Open for SDE &amp; AI/ML Engineering Opportunities</p>
            </div>

            <p style="font-size: 0.85rem; color: var(--text-secondary); margin-bottom: 1.25rem;">
              Interested in collaborating or discussing engineering roles? Reach out directly—my inbox is always open.
            </p>

            <div class="clipboard-interactive-box">
              <span id="email-address-text" class="clipboard-text">{p['email']}</span>
              <button id="copy-email-btn" type="button" class="btn btn-success" style="padding: 0.35rem 0.75rem; font-size: 0.75rem;" aria-label="Copy email address to clipboard" title="Copy email address">
                <span>Copy</span>
                <span aria-hidden="true">📋</span>
              </button>
            </div>

            <a href="mailto:{p['email']}" class="btn btn-success" style="width: 100%; text-align: center;">
              <span>Send Direct Email ✉</span>
            </a>
          </div>

          <!-- Col 2: Contact Visual -->
          <div class="about-img-box" style="display: flex; align-items: center; justify-content: center; background-color: var(--bg-surface);">
            <img src="assets/images/project-dogesh.svg" alt="Contact Threat Scanner" loading="lazy" decoding="async" width="400" height="400" />
          </div>

          <!-- Col 3: Direct Social Channels (bg-dark) -->
          <div class="bg-dark contact-thumb-box">
            <div class="section-title" style="margin-bottom: 1rem;">
              <h1 style="font-size: 1.15rem;">Connect</h1>
              <p class="color-yellow">Coding &amp; Professional Profiles</p>
            </div>

            <div class="contact-channel-list">
              <a href="{p['linkedin']}" target="_blank" rel="noopener noreferrer" class="contact-channel-item" title="LinkedIn Profile">
                <span class="channel-icon">◈</span>
                <span>LinkedIn</span>
                <span style="margin-left: auto;">↗</span>
              </a>
              <a href="{p['github']}" target="_blank" rel="noopener noreferrer" class="contact-channel-item" title="GitHub Profile">
                <span class="channel-icon">◈</span>
                <span>GitHub</span>
                <span style="margin-left: auto;">↗</span>
              </a>
              <a href="{p['leetcode']}" target="_blank" rel="noopener noreferrer" class="contact-channel-item" title="LeetCode Profile">
                <span class="channel-icon">◈</span>
                <span>LeetCode</span>
                <span style="margin-left: auto;">↗</span>
              </a>
              <a href="{p.get('codeforces', 'https://codeforces.com')}" target="_blank" rel="noopener noreferrer" class="contact-channel-item" title="Codeforces Profile">
                <span class="channel-icon">◈</span>
                <span>Codeforces</span>
                <span style="margin-left: auto;">↗</span>
              </a>
              <a href="{p.get('codechef', 'https://codechef.com')}" target="_blank" rel="noopener noreferrer" class="contact-channel-item" title="CodeChef Profile">
                <span class="channel-icon">◈</span>
                <span>CodeChef</span>
                <span style="margin-left: auto;">↗</span>
              </a>
              <a href="{p.get('hackerrank', 'https://hackerrank.com')}" target="_blank" rel="noopener noreferrer" class="contact-channel-item" title="HackerRank Profile">
                <span class="channel-icon">◈</span>
                <span>HackerRank</span>
                <span style="margin-left: auto;">↗</span>
              </a>
            </div>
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

  <!-- Site Footer (Stimulus Style) -->
  <footer class="site-footer" role="contentinfo">
    <div class="container footer-inner">
      <p>© <span id="year-span">2026</span> {p['shortName']}. Built with semantic HTML, modern CSS &amp; privacy-first principles.</p>
      <div class="footer-social-links">
        <a href="{p['github']}" target="_blank" rel="noopener noreferrer" class="footer-social-link">GitHub</a>
        <a href="{p['linkedin']}" target="_blank" rel="noopener noreferrer" class="footer-social-link">LinkedIn</a>
        <a href="{p['leetcode']}" target="_blank" rel="noopener noreferrer" class="footer-social-link">LeetCode</a>
      </div>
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
    print("[SUCCESS] Synchronized Stimulus template data -> index.html")
    print(f"[BACKUP] Archived backup created in {HISTORY_DIR}/")

if __name__ == "__main__":
    sync()
