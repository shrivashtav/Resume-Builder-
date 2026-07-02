#!/usr/bin/env python3
"""
Resume Keyword Matcher
-----------------------
Compares a resume against a job description and reports:
  - A match score (%)
  - Keywords from the job description found in the resume
  - Important keywords missing from the resume

Usage:
    python resume_keyword_matcher.py resume.txt job_description.txt
    python resume_keyword_matcher.py            (interactive mode - paste text)

Supports .txt files directly. If PyPDF2 is installed, .pdf files also work.

Author: (your name here)
"""

import re
import sys
import os
from collections import Counter

# ---------------------------------------------------------------------------
# A compact built-in stopword list (no external NLP library required)
# ---------------------------------------------------------------------------
STOPWORDS = set("""
a about above after again against all am an and any are aren't as at be
because been before being below between both but by can't cannot could
couldn't did didn't do does doesn't doing don't down during each few for
from further had hadn't has hasn't have haven't having he he'd he'll he's
her here here's hers herself him himself his how how's i i'd i'll i'm i've
if in into is isn't it it's its itself let's me more most mustn't my myself
no nor not of off on once only or other ought our ours ourselves out over
own same shan't she she'd she'll she's should shouldn't so some such than
that that's the their theirs them themselves then there there's these they
they'd they'll they're they've this those through to too under until up
very was wasn't we we'd we'll we're we've were weren't what what's when
when's where where's which while who who's whom why why's with won't would
wouldn't you you'd you'll you're you've your yours yourself yourselves
using use used via etc within across per year years experience strong
excellent good ability skills work team role job company including
""".split())

# Words that are generic resume/job filler and add no real signal
GENERIC_NOISE = {
    "responsibilities", "requirements", "qualifications", "preferred",
    "required", "must", "plus", "including", "please", "candidate",
    "candidates", "applicant", "applicants", "position", "opportunity",
}


def read_file(path):
    """Read text from a .txt or (optionally) .pdf file."""
    ext = os.path.splitext(path)[1].lower()

    if ext == ".pdf":
        try:
            from PyPDF2 import PdfReader
        except ImportError:
            sys.exit(
                "PDF support requires PyPDF2. Install it with:\n"
                "    pip install PyPDF2\n"
                "...or save your file as .txt instead."
            )
        reader = PdfReader(path)
        return "\n".join(page.extract_text() or "" for page in reader.pages)

    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        return f.read()


def tokenize(text):
    """Lowercase, strip punctuation, split into words, drop stopwords/noise."""
    text = text.lower()
    words = re.findall(r"[a-zA-Z][a-zA-Z0-9+#.\-]{1,}", text)
    cleaned = []
    for w in words:
        w = w.strip(".-")
        if len(w) < 3:
            continue
        if w in STOPWORDS or w in GENERIC_NOISE:
            continue
        cleaned.append(w)
    return cleaned


def extract_keywords(job_text, top_n=25):
    """Pull the most frequent meaningful words from the job description."""
    words = tokenize(job_text)
    counts = Counter(words)
    return counts.most_common(top_n)


def match_report(resume_text, job_text, top_n=25):
    resume_words = set(tokenize(resume_text))
    job_keywords = extract_keywords(job_text, top_n=top_n)

    matched = []
    missing = []

    for word, freq in job_keywords:
        if word in resume_words:
            matched.append((word, freq))
        else:
            missing.append((word, freq))

    total = len(job_keywords)
    score = round((len(matched) / total) * 100, 1) if total else 0.0

    return {
        "score": score,
        "matched": matched,
        "missing": missing,
        "total_keywords": total,
    }


def print_report(report):
    print("\n" + "=" * 50)
    print("        RESUME ↔ JOB DESCRIPTION MATCH REPORT")
    print("=" * 50)
    print(f"\nMatch Score: {report['score']}%  "
          f"({len(report['matched'])}/{report['total_keywords']} keywords found)\n")

    print("✅ Matched Keywords:")
    if report["matched"]:
        for word, freq in report["matched"]:
            print(f"   - {word}  (appears {freq}x in job post)")
    else:
        print("   (none)")

    print("\n❌ Missing Keywords (consider adding these to your resume):")
    if report["missing"]:
        for word, freq in report["missing"]:
            print(f"   - {word}  (appears {freq}x in job post)")
    else:
        print("   (none — great coverage!)")

    print("\n" + "=" * 50)
    if report["score"] >= 70:
        print("Verdict: Strong match. Your resume aligns well with this job.")
    elif report["score"] >= 40:
        print("Verdict: Moderate match. Consider weaving in a few missing keywords.")
    else:
        print("Verdict: Weak match. Tailor your resume more closely to this posting.")
    print("=" * 50 + "\n")


def interactive_mode():
    print("No files provided — paste your text instead.\n")
    print("Paste your RESUME text, then press Enter and type END on its own line:")
    resume_lines = []
    while True:
        line = input()
        if line.strip() == "END":
            break
        resume_lines.append(line)

    print("\nPaste the JOB DESCRIPTION text, then press Enter and type END on its own line:")
    job_lines = []
    while True:
        line = input()
        if line.strip() == "END":
            break
        job_lines.append(line)

    return "\n".join(resume_lines), "\n".join(job_lines)


def main():
    if len(sys.argv) == 3:
        resume_path, job_path = sys.argv[1], sys.argv[2]
        resume_text = read_file(resume_path)
        job_text = read_file(job_path)
    elif len(sys.argv) == 1:
        resume_text, job_text = interactive_mode()
    else:
        sys.exit("Usage: python resume_keyword_matcher.py [resume.txt job_description.txt]")

    report = match_report(resume_text, job_text)
    print_report(report)


if __name__ == "__main__":
    main()
