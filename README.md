# cvsu-research skill for Claude Code

A Claude Code skill for CvSU – Tanza Campus capstone research. It keeps an Obsidian research vault, writes APA 6th source notes,
follows the CvSU capstone template, and checks Word manuscripts against it. No research data is included.

## Install on a PC

```powershell
git clone https://github.com/PixelDev-Vic/cvsu-research-skill.git
cd cvsu-research-skill
.\install.ps1
```

Then restart Claude Code. To update later: `git pull`, then `.\install.ps1` again.

## What else it needs
- Your research folder at `%USERPROFILE%\Downloads\CvSU Research` (Claude asks if it's somewhere else). The vault is created inside it the first time.
- The CvSU `Capstone-Project-template.docx` in your research folder (not included in this repo).
- For the build tools: Windows with Microsoft Word, and `pip install pymupdf lxml`.
- Optional: Obscura (headless browser) for fetching journal pages; the skill falls back to a normal web fetch.

## Contents
- `cvsu-research/SKILL.md`: the skill
- `cvsu-research/references/`: the CvSU template breakdown and the professor revision standards (rules for every paper)
- `cvsu-research/assets/`: vault templates (source, project, chapter, log), Home page, Sources base
- `cvsu-research/scripts/`: `fetch-source.ps1`, and `build/` (Word export, page numbers, audit, proofreading)
