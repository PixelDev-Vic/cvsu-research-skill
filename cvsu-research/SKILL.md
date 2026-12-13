---
name: cvsu-research
description: Manage the user's CvSU research in their Obsidian research vault (default: Downloads\CvSU Research\Vault) — capstone and any other research project. Use this whenever the user adds a paper, PDF, article, DOI or URL to their research; asks for a literature note, RRL entry or APA citation; updates a capstone chapter, objectives, adviser/panel feedback or deadlines; wants to draft or revise a chapter section (Introduction, RRL, Methodology, etc.) from their sources; logs research progress ("log today", "what did I do on the capstone"); or mentions their vault, thesis, capstone, or CvSU research — even if they don't say "Obsidian".
---

# CvSU Research Vault

The user is a BSIT student at Cavite State University – Tanza Campus. Their research lives in one Obsidian vault, and this skill keeps it organized so that every claim in their papers can be traced back to a real source note.

**Research folder:** `%USERPROFILE%\Downloads\CvSU Research` (if the user keeps it elsewhere, ask once and use that path).
**Vault:** `<research folder>\Vault`

If the vault folder doesn't exist yet, set it up first (see *Setting up the vault*).

**CvSU capstone template:** `references/cvsu-capstone-template.md` breaks down the official manuscript template (the user's copy of `Capstone-Project-template.docx` in the research folder; ask for it if it's missing): document order, every chapter's required sections, formatting, standard tables, and the adviser's comments. Read it before you set up a capstone project, outline or draft any chapter, check a manuscript, or answer a "what goes in…" or "how should I format…" question. The template is the authority. When it disagrees with general academic habits **or with the user's own proposal or earlier drafts** (citation style, number and order of objectives, section names, tense, table formats), follow the template, because the panel grades against it. Tell the user what you changed so they can carry it into the Word manuscript.

**Citation style:** each project note has a `citation_style` property. Use it everywhere for that project (source notes' `apa` field, in-text citations, References lists). For CvSU capstones it is **APA 6th edition**, as the template requires (`doi:10.xxxx` and `Retrieved from URL`, not APA 7's `https://doi.org/` form). For other projects, ask the user if the property is empty rather than guessing. For Obsidian syntax (wikilinks, properties, callouts, embeds) follow the `obsidian:obsidian-markdown` skill; for `.base` files follow `obsidian:obsidian-bases`.

## Layout

```
Vault/
├── Home.md                      # entry point: projects, recent logs, open tasks
├── Projects/
│   └── <Project Name>/
│       ├── <Project Name>.md    # overview: title, objectives, scope, deadlines, status
│       ├── Chapters/            # one note per chapter, e.g. "Ch1 - Introduction.md"
│       ├── Feedback.md          # adviser/panel comments and what was done about them
│       └── Drafts/              # generated drafts, kept apart from chapter notes
├── Sources/                     # one literature note per source, shared by all projects
├── Log/                         # daily notes, YYYY-MM-DD.md
├── Templates/                   # copies of the templates in this skill's assets/
├── Attachments/                 # PDFs and images
└── Sources.base                 # table of all sources (assets/Sources.base)
```

Sources sit in one shared folder because the same paper often gets cited in more than one project. A source's `projects` property lists which projects use it.

## Note shapes

Use the templates in `assets/templates/` for every new note: `source.md`, `project.md`, `chapter.md`, `log.md`. Keeping the frontmatter consistent is what makes `Sources.base` and the Home page work, so fill each property in, or leave it empty. Don't rename or drop properties.

Naming:
- Source: `Author Year - Short Title.md`, e.g. `Panko 1998 - Spreadsheet Errors.md`. For two authors, `Smith & Lee 2020 - ...`. For three or more, `Smith et al. 2020 - ...`. This matches how the source is cited in text, so a wikilink reads like a citation.
- Chapter: `Ch<N> - <Name>.md`.
- Log: `YYYY-MM-DD.md` in `Log/`. Use today's real date.

## Workflows

### 1. Add a source (literature note)

Input can be a PDF, a URL, a DOI, pasted text, or just "Panko 1998 spreadsheet errors".

1. Read the source itself. Use the `pdf` skill for PDFs. For a URL or DOI, use **Obscura** first (see *Fetching web sources with Obscura*), then fall back to `obsidian:defuddle` or a web fetch if it fails. If you can only see a title or abstract, say so, set `status: abstract-only`, and write only what the abstract supports.
2. Build the reference in the project's `citation_style` from the source's own metadata (title page, journal header, DOI record, or the `citation_*` tags Obscura returns). If a detail can't be confirmed (pages, issue, DOI), leave it out and add `#needs-check` rather than guessing. A made-up DOI or page range in a capstone is the kind of error panels catch and it costs credibility.
3. Fill in `source.md`: summary, key findings, method, and any quotes **with page numbers**. Write the summary in your own words so the user can paraphrase from it safely.
4. In **Relevance**, link the finding to specific project notes, e.g. "Supports the problem statement in [[Ch1 - Introduction]]: manual entry error rate 1–4%". This section is what makes the note useful later, so make it concrete.
5. If a PDF was given, copy it into `Attachments/` and embed it with `![[file.pdf]]`.
6. Add the project name to `projects`, and add a link to the source under the relevant chapter's **Sources used** list.

Before creating a note, check `Sources/` for an existing one (same author and year) and update it instead of duplicating it.

### Fetching web sources with Obscura

Obscura is a headless browser installed at `%LOCALAPPDATA%\Programs\Obscura\obscura.exe` (also on PATH). It runs the page's JavaScript, so it can read journal and publisher pages that plain fetches get blocked on or only see empty. Use the helper script in this skill. It takes a URL, or a DOI in `10.xxxx/...` or `doi:10.xxxx/...` form:

```powershell
$fs = "$env:USERPROFILE\.claude\skills\cvsu-research\scripts\fetch-source.ps1"
powershell -NoProfile -ExecutionPolicy Bypass -File $fs "<url or DOI>"                    # citation metadata as JSON
powershell -NoProfile -ExecutionPolicy Bypass -File $fs "<url or DOI>" -Mode markdown -Out "<file>.md"  # full text as Markdown
```

- **Metadata first.** The default mode returns the page's `citation_*`, `dc.*` and `og:*` tags: authors, title, journal, volume, issue, first and last page, publication date, DOI, and `citation_pdf_url`. Build the reference from these fields, check them against the page text, and add `#needs-check` for any field that's missing.
- **Full text second.** Markdown mode returns the whole rendered page, including site menus. Save it to a file in the scratchpad and read only the article sections, rather than printing it into the conversation. Take page numbers for quotes from the PDF, not the HTML.
- **PDF link.** When `citation_pdf_url` is present and the article is open access, download that PDF to `Attachments/` and use the `pdf` skill on it for quotes with page numbers.
- **Limits.** Obscura doesn't get past paywalls, logins, Cloudflare or other bot challenges, or CAPTCHAs, and you must never try to get around them. If a page is blocked or only shows the abstract, set `status: abstract-only` and tell the user so they can download the PDF through the CvSU library or the publisher and add it themselves.

### 2. Track a project and its chapters

- **New project:** create `Projects/<Name>/` from `project.md`, plus one chapter note per chapter. For a CvSU capstone, use the template's chapters (Ch1 Introduction, Ch2 Review of Related Literature, Ch3 Methodology, Ch4 Results and Discussion, Ch5 Summary, Conclusion and Recommendations). Pre-fill each chapter's **Outline** with the template's required sections, so missing sections stay visible. Compare the project's objectives with the template's 5-objective structure and flag any gap. If the user has a proposal or manuscript, fill the notes from it: title, objectives, scope and limitations, methodology, and the sources it already cites (each one becomes a source note).
- **Feedback:** add each adviser or panel comment to `Feedback.md` as a task with the date and who gave it. Tick it off with a note on what changed once it's addressed. Link the chapter it affects.
- **Deadlines:** put them in the project note's `deadlines` section as tasks with dates (`- [ ] 2026-12-01 Submit Ch1–3 to adviser`), so they show up on Home.
- **Status updates:** change the chapter's `status` property (`not-started`, `outlining`, `drafting`, `for-review`, `revising`, `done`) and add one line under **Progress** saying what changed.

### 3. Write from the vault

When the user asks for a draft (an RRL section, the project context, a synthesis):

1. Gather the relevant source notes from `Sources/` by project, tags and the chapter's **Sources used** list. Read them, not just their titles.
2. Follow the section's structure and conventions from `references/cvsu-capstone-template.md` (required sub-sections, run-in bold headings, "Table N shows…" before each table, third person "the researchers"). Write only claims that a source note supports, and cite them in-text in the project's citation style (Panko, 1998). If the argument needs support the vault doesn't have, don't fill the gap from memory. Mark it `[NEEDS SOURCE: what kind of evidence]` and list these gaps at the end. The user can only defend claims they can trace.
3. For an RRL, synthesize by theme (group sources that agree or disagree) instead of summarizing papers one by one. Close with how the literature leads to the user's project. That gap statement is what panels look for.
4. Match the user's register. Their proposal is formal academic English with a few casual lines in Methodology. Default to formal, since panels expect it, but keep their own terms (their system and module names).
5. Save the draft to `Projects/<Name>/Drafts/<Chapter> - <section> - YYYY-MM-DD.md`, ending with a **References** list in the project's citation style (alphabetical; the hanging indent is applied in Word later). Don't overwrite chapter notes. The user decides what moves into the real manuscript.

### 4. Daily research log

For "log this", "what I did today" or the end of a work session: append to `Log/YYYY-MM-DD.md` (create it from `log.md` if it doesn't exist). Record what was done, decisions and *why* they were made, problems, and next steps as tasks. Link the project, chapters and sources involved. Keep it short and in the user's words. If the user asks "what did I do last week", read the logs for that range and summarize them.

### 5. Versioning deliverables (Word, PDF, PPT)

Manuscripts and decks for submission live in the project's folder outside the vault, e.g. `<Project>\Title Proposal\`. Version them so the user can always tell which files are newest:

- One folder per version: `v<N> - <YYYY-MM-DD> - <short summary of what changed>`. Only the newest folder name ends in `(LATEST)`; remove that tag from the previous folder when you add a new one.
- Files inside: `<Surname> - <Title Proposal | Title Defense | …> - v<N> - <YYYY-MM-DD>.<ext>`.
- Never overwrite an earlier version. Any change the user will submit becomes `v<N+1>`.
- Build Word manuscripts on a **copy of the CvSU template file**, never a fresh document, and never edit the original template. Fill the template's own paragraphs and tables. To add more of an element, clone the template's sample of it (heading, body text, numbered objective, run-in heading, caption, table row, reference). This keeps its styles, numbering, headers/footers, section breaks and page-number covers. Fill the template's own conceptual-framework drawing; any new text in its textboxes needs an explicit black color, because the shape default is white. **Never remove anything from the template**: not pages, not forms (the Manuscript Approval Form with its VPAA-QF-18 / V01-2023-03-20 codes and logo), not co-author lines, not Acknowledgment, Abstract or Ch4–5. Only fill. Where there's no content yet, leave the template's own text, red formatting and adviser comments as they are. Replace sample text only where real content takes its place. Adviser comments stay unless the exact text they're attached to was replaced; say how many were affected.
- After building, audit template fidelity: every style and list must match the template's definitions; headers/footers, sections and margins must be the same; no sample text or red text left; TOC and list page numbers must match the exported PDF.
- Add an entry at the top of the folder's `CHANGELOG.md`: what changed and why, in plain words, plus what was carried over or still needs the user's input.
- Before writing, check for a `~$` lock file. If the user has a version open in Word, they may be filling placeholders, so remind them to copy those into the new version.
- Update the project note's checklist in the vault to point at the latest version.

## Setting up the vault

When the vault doesn't exist:
1. Create the folders above, plus `.obsidian/` containing `app.json` with `{"attachmentFolderPath": "Attachments", "newFileLocation": "folder", "newFileFolderPath": "Log"}` and `templates.json` with `{"folder": "Templates"}`, so Obsidian's core Templates plugin finds the templates.
2. Copy `assets/templates/*` into `Templates/`, `assets/Sources.base` and `assets/Home.md` to the vault root, and `references/cvsu-capstone-template.md` to `Reference/CvSU Capstone Template.md`, so the user can read it in Obsidian too.
3. Look in the research folder for project folders. Offer to import each one as a project using workflow 2.
4. Tell the user to open it in Obsidian: *Open folder as vault* → pick `Vault`.

## Ground rules

- **Professor revisions are standards for every paper.** Before building or checking any manuscript, read `Vault/Reference/Professor Revision Standards.md` (copy it there from `references/professor-revision-standards.md` the first time) and apply every rule in it. When a professor's revision comes in for one paper, log it in that project's `Feedback.md`, add it to that note as a rule, and carry it into every other paper's next version.

- Diagrams (DFDs, frameworks, flowcharts): route flows so no two lines cross. Send return flows around the outside and reposition entities when that's needed. Render the diagram and check it before using it.
- Include only what the current submission stage asks for. For a title proposal, the screen layout is a low-fidelity prototype (wireframes); don't add high-fidelity screens or later-stage material unless the user asks.

- Never invent a source, author, year, DOI, page number or quote. Anything unconfirmed gets `#needs-check`.
- Edit notes in place, append rather than rewrite, and never delete the user's notes without asking.
- Use wikilinks (`[[Note]]`) between notes, not Markdown links, so Obsidian's backlinks and graph work.
- After changing the vault, give a short list of the notes you created or changed, as clickable paths.

## Build tools (Word manuscripts)

`scripts/build/` holds the tools that check a manuscript built on the CvSU template. They need Windows with Microsoft Word, and Python with `pymupdf` and `lxml`.

1. `word_export.ps1 -Docx <file.docx> -Pdf <file.pdf>` updates the fields and TOC in a hidden Word, saves, and exports the PDF.
2. `python update_pages.py <docx> <pdf>` writes the page numbers of the TOC, lists of figures/tables and List of Appendices from the PDF. Re-export and repeat until it prints "0 page numbers changed". Never type page numbers by hand.
3. `python audit_paper.py <template.docx> <paper.docx> <paper.pdf> <deck.pptx or -> --config paper.json [--master] [--online]` checks the DCIT 60 checklist, template fidelity, voice and tense, APA 6th references and TOC page numbers. `paper.json` gives the title, the researchers' names and exceptions; copy `paper.example.json`.
4. `proof.ps1 -Docx <file.docx>` lists Word's spelling and grammar flags.

More rules:
- Add only content that is already in the group's paper. Don't write new chapters, terms or diagram steps they haven't written; list what's missing for them instead.
- Never start a long render or export the user hasn't asked for.
