# Scanline — Resume Keyword Matcher (Web App)

A browser-based tool that compares a resume against a job description and reports how well they match — highlighting keywords that are present and, more importantly, keywords that are **missing**. Runs entirely client-side: no backend, no server, no data ever leaves the browser.

Visual style: clean, light, and approachable — soft indigo accents, warm off-white background, rounded cards and pill-shaped tags, with subtle ambient color washes instead of a harsh dark "hacker terminal" look.

## Why this project
Applicant Tracking Systems (ATS) scan resumes for keyword overlap with the job posting before a human ever sees them. This tool simulates that check in real time, giving a quick, actionable score plus a list of terms to add — with an animated gauge and keyword breakdown.

## Files
- `index.html` — the full web app (HTML/CSS/JS in a single file, no build step, no dependencies)
- `resume_keyword_matcher.py` — a CLI version of the same logic (optional, for a Python-flavored bullet point too)

## Features
- Paste resume + job description directly in the browser — instant results, no upload
- Drag-and-drop or upload `.txt` **or `.pdf`** files for either side (PDF text extraction via pdf.js)
- One-click "Load example" data to demo instantly
- Multi-word phrase matching (e.g. "project management", "machine learning") in addition to single keywords, toggleable
- Live word counts as you type
- **Animated scan sequence** — cycling status messages and a progress bar while the "analysis" runs, before results reveal
- Animated match-score gauge (color shifts red → amber → green based on strength)
- **Reactive ambient background** — a slowly rotating radar sweep, a faint structural grid, and a glow that shifts color to match your last scan's score tier
- Keyword chips: matched vs. missing, with frequency counts
- Interactive improvement flow: after a scan, the app asks if you want suggestions. If yes, it generates a suggested "Additional Skills" line plus resume-style bullet suggestions for each missing keyword, and drops them into an editable draft you can copy or download
- Downloadable plain-text scan report (includes suggestions if generated)
- Fully responsive, keyboard-accessible, respects reduced-motion preference (radar sweep and progress animation are disabled under `prefers-reduced-motion`)

## How to run it
Just open `index.html` in any browser. To host it live (recommended for your CV link):
1. Push this folder to a GitHub repo
2. Enable GitHub Pages (Settings → Pages → deploy from main branch)
3. Or drag-and-drop the folder into [Netlify Drop](https://app.netlify.com/drop) for an instant live URL

## Possible extensions (good talking points in an interview)
- Swap frequency-based matching for TF-IDF or cosine similarity
- Support resume upload (PDF/DOCX parsing via a library like pdf.js)
- Add a history/local-storage feature to compare against multiple job postings
- Weight keywords by section (skills section vs. filler text)

## Tech
HTML, CSS, vanilla JavaScript. No frameworks, no build tools, no backend. Uses [pdf.js](https://mozilla.github.io/pdf.js/) via CDN for optional client-side PDF text extraction (falls back gracefully to .txt-only if it fails to load, e.g. offline).

## CV bullet point
*Built a client-side web app that parses resume and job description text, applies keyword and phrase-frequency analysis with custom NLP preprocessing, and generates an interactive, rule-based suggestion engine that drafts tailored resume improvements — with an animated match-score gauge, file upload, and exportable reports — zero backend, fully responsive.*
