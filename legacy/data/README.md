# Instant Portfolio & Resume Update Guide

Whenever you update your resume or add new projects (even every 2–4 days), you **never** need to manually edit HTML or CSS.

---

## ⚡ How to Update in 3 Steps (10 Seconds)

### Step 1: Open `data/portfolio-data.json`
All your portfolio content lives in this single structured file:
* **`profile`**: Email, phone, titles, status.
* **`stats`**: LeetCode numbers, CGPA, metrics.
* **`projects`**: Project cards, live demo URLs, GitHub links, tags.
* **`experience`**: Internships, roles, and bullet points.
* **`skills`**: Categorized lists (Languages, AI/ML, Backend, etc.).
* **`education`**: Degrees, coursework, CGPA.
* **`publications`**: Research papers and conferences.

### Step 2: Add or Edit Your Items
To add a new project, simply copy-paste a new block into the `"projects"` array:
```json
{
  "id": "new-ai-project",
  "title": "New AI System Title",
  "summary": "One-line problem and solution narrative.",
  "keyMetric": "Achieved 95% accuracy • 25ms response time",
  "image": "assets/images/project-new.svg",
  "tags": ["FastAPI", "React", "Gemini API"],
  "categories": "ai backend",
  "isLive": true,
  "liveBadgeText": "LIVE IN PRODUCTION",
  "primaryBtnText": "Live Demo",
  "primaryBtnLink": "https://your-demo.vercel.app/",
  "secondaryBtnText": "GitHub",
  "secondaryBtnLink": "https://github.com/anirudh-alimineti/repo"
}
```

### Step 3: Run the Sync Script
In your terminal, run:
```powershell
python sync_data.py
```
**Done!** `index.html` is regenerated with semantic HTML, responsive card layouts, and SEO tags.

---

## 🛡️ Automatic Version History & Archival

Every time you run `python sync_data.py`:
* The previous version of `portfolio-data.json` and `index.html` is automatically saved with a timestamp in `data/history/` (e.g. `data/history/portfolio-data_20260816_140723.json`).
* You will **never lose past project descriptions, older internships, or previous metrics**.
