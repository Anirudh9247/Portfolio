# Alimineti Anirudh — Personal Portfolio Website

Portfolio website for **Alimineti Anirudh** (Software Development Engineer — Backend & AI Solutions).

Built with semantic HTML5, modern CSS3 (Custom Properties & Fluid Typography), and vanilla ES6 JavaScript.

---

## Technical Stack & Highlights

* **Role:** Software Development Engineer — Backend & AI Solutions
* **Education:** B.Tech in CSE (AI & ML) at ACE Engineering College (CGPA: 8.78 / 10)
* **Core Technologies:** FastAPI, Python, PostgreSQL, React, Next.js, Node.js, Supabase, Claude API, Gemini API, Qiskit
* **Featured Projects:**
  1. **Quantum Random Number Generator (QRNG) Platform** (Python, Qiskit, FastAPI, Next.js, PostgreSQL — Published in IJSREM 2026)
  2. **MentorMesh** — AI Mentor Discovery & Matching Platform (FastAPI, React, PostgreSQL, Claude AI)
  3. **DogeshSignal** — AI Scam & Fraud Detection Platform (FastAPI, React, Supabase, Gemini API)
* **Performance & Security:**
  * Strict Content-Security-Policy (CSP) headers
  * Zero-tracker architecture
  * `rel="noopener noreferrer"` across all external outbound links
  * WCAG AA contrast compliance and keyboard navigation focus states

---

## Directory Structure

```
Portfolio/
├── assets/
│   ├── images/
│   │   ├── avatar.svg            # Custom Alimineti Anirudh vector avatar
│   │   ├── favicon.svg           # Custom 'AA' vector favicon
│   │   ├── project-qrng.svg      # Quantum RNG platform diagram preview
│   │   ├── project-mentormesh.svg# MentorMesh architecture preview
│   │   └── project-dogesh.svg    # DogeshSignal threat scanner preview
│   └── docs/
│       ├── README.md
│       └── resume.pdf            # (Place your PDF resume here)
├── css/
│   ├── tokens.css                # Fluid typography & dual-theme HSL tokens
│   └── main.css                  # Layout, timeline, education grid & responsive styles
├── js/
│   └── main.js                   # Theme toggle, scrollspy, interactive copy & filter
├── index.html                    # Semantic HTML5 markup, Schema.org metadata & CSP
└── README.md
```

---

## Local Preview

Run using Python's built-in server:

```powershell
python -m http.server 8000
```
Then visit `http://localhost:8000` in your web browser.

---

## 30-Second Free Deployment

### GitHub Pages / Cloudflare Pages / Vercel
1. Initialize git and commit:
   ```bash
   git init
   git add .
   git commit -m "feat: portfolio release for Alimineti Anirudh"
   git branch -M main
   git remote add origin https://github.com/anirudh-alimineti/portfolio.git
   git push -u origin main
   ```
2. Connect the repository to **Cloudflare Pages** or **Vercel** for instant edge hosting and free automated SSL.
