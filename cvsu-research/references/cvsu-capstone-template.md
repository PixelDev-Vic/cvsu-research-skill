---
type: reference
source: "Capstone-Project-template.docx (CvSU – Tanza Campus)"
institution: Cavite State University – Tanza Campus, Department of Information Technology
tags: [reference, template, cvsu]
---

# CvSU BSIT Capstone Manuscript Template

The official Word template, broken down so drafts can follow it. Comments marked 💬 are by **Joyce Erika S. Senaris** (listed in the template as Adviser and Department Chair). Treat them as requirements.

> [!important] Rules that are easy to miss
> - **Citations follow APA 6th edition.** The template says this twice (RRL and References). References are listed as `Surname, Initials. (Year). Title in italics and sentence case. Retrieved from URL` with a hanging indent.
> - **5 specific objectives** in this order: (1) design, with features listed; (2) develop, naming the hardware/software; (3) test with ISO 25010 criteria; (4) evaluate usability; (5) prepare an implementation plan. The Conclusion answers objectives 1–5 one by one.
> - **Discussion comes before every table or figure** (💬 "discussion first before the figure or table"; 💬 "Discuss each table").
> - **Ch4 System Testing and System Evaluation use one table per ISO 25010 criterion.**
> - The Summary mirrors the Abstract: ¶1 objectives, ¶2 methodology, ¶3 overall testing and evaluation results.
> - The TOC, lists and approval sheet are **tables with invisible borders**. Add rows by copying a whole existing row (💬) so the formatting carries over. For a proposal, leave page numbers blank where they don't exist yet.

## Page and type formatting

| Item | Setting |
|---|---|
| Paper | A4 (210 × 297 mm) |
| Margins | Left **1.5 in** (binding), top / right / bottom **1 in** |
| Body font | Arial 11 pt (Normal style) |
| Body paragraphs | Justified, **double-spaced**, first-line indent 0.5 in |
| Chapter titles (INTRODUCTION, REVIEW OF RELATED LITERATURE, …) | ALL CAPS, bold, centered (Heading 4), each on a new page |
| Section headings (Project Context, Objectives of the Study, …) | Bold, flush left, title case (Heading 2 / Heading 5) |
| Sub-topics in RRL, Ch3 stages, Definition of Terms | **Run-in bold heading** at the start of the paragraph, e.g. "**Related literature title in sentence case.** Text…" |
| Table captions | Above the table, flush left: `Table N. Caption in sentence case` |
| Figure captions | Below the figure, centered: `Figure N. Caption in sentence case` |
| References | Hanging indent 0.5 in, alphabetical, APA 6th |
| Page numbers | In the header/footer. Prelims use roman numerals (iii, iv, …), and the main text starts at 1 on the first INTRODUCTION page |

## Document order

### Preliminary pages
1. **Title page.** Title in ALL CAPS, bold, **inverted pyramid** (longest line on top). "Undergraduate Capstone Project / Submitted to the Faculty of the / Cavite State University - Tanza Campus / Tanza, Cavite / In partial fulfillment / of the requirements for the degree of / Bachelor of Science in Information Technology". Authors in bold, as `FNAME MI SURNAME`. Month Year (💬 month and year of completion).
2. **Manuscript Approval Form** (VPAA-QF-18). Header: Republic of the Philippines / CAVITE STATE UNIVERSITY / Don Severino delas Alas Campus / Indang, Cavite / TANZA CAMPUS / Department of Information Technology. Fields: Thesis Title, Name of Author(s), Degree Program. Signatories:
   - Joyce Erika S. Senaris (Adviser)
   - Angel A. Duales (Technical Critic)
   - Joyce Erika S. Senaris (Department Chair)
   - Ritch M. Banate, PhD (College/Campus R and D Coordinator)
   - Mildred A. Sebastian (Dean/Campus Administrator)
3. **Biographical Data** (one page per researcher; 💬 final manuscript only). Three paragraphs: (1) **bold full name** + family background; (2) elementary, junior and senior high; (3) tertiary, ending with "The trainee hopes to obtain [their] degree in [Month Year]" (💬 month and year of graduation).
4. **Acknowledgment.** "The authors would like to extend their warmest thanks…", then one paragraph per person: adviser, technical critic, department chair, research coordinator, campus administrator, others. Signed **THE AUTHORS** (right-aligned).
5. **Personal Acknowledgment.** One page per researcher, different for each, signed with the full name in bold, right-aligned.
6. **Abstract.** Bold heading paragraph: `SURNAME, NAME MI., … Title. Undergraduate Capstone Project. Bachelor of Science in Information Technology. Cavite State University, Tanza Campus, Tanza, Cavite. Month Year. Adviser: Name.` (💬 date of completion). Then:
   - ¶1 "The study was conducted from [Month Year] to [Month Year] at … Specifically, the study aimed to (1) design…; (2) develop… using…; (3) test… in terms of [ISO 25010 criteria]; (4) evaluate the usability…; and (5) prepare an implementation plan."
   - ¶2 methodology used.
   - ¶3 overall testing and evaluation results.
7. **Table of Contents.** Then **List of Tables**, **List of Figures**, **List of Appendix Tables**, **List of Appendix Figures** and **List of Appendices**, each a two- or three-column invisible table (number | caption | page).

### Main text
8. **Title block** (first page of text): title (inverted pyramid), author name, then "An undergraduate capstone project manuscript submitted to the faculty of the Department of Information Technology, Cavite State University-Tanza Campus, Tanza, Cavite in partial fulfillment of the requirements for the degree of Bachelor of Science in Information Technology. Contribution No. ____. Prepared under the supervision of <Full Name of Adviser>."

#### INTRODUCTION (Chapter 1)
- *(opening paragraphs)*: the technology used, the problem, and the aim of the study.
- **Project Context**: existing problems that justify the project, with a strong justification for the chosen problem.
- **Objectives of the Study**: "The general objective of the study was to develop … that …". "Specifically, the study aimed to:" then the 5 objectives above, with sub-items (features for obj. 1; ISO 25010 criteria applicable to the system for obj. 3).
- **Purpose and Description**: why the system is being developed.
- **Time and Place of the Study**: "The study was conducted at … from … to …".
- **Scope and Limitations of the Study**: nature, coverage and time frame. Deliverables by feature and function. Limitations = what isn't included.
- **Conceptual Framework**: an **Input–Process–Output (IPO)** model. Input = Knowledge, Software and Hardware Requirements. Process = the development model. Output = the fully functional system, then Evaluation (a feedback loop). One paragraph each for input, process and output. *Figure 1. Conceptual framework.*
- **Definition of Terms**: "The following terms are operationally defined in the study:" then "**Term** refers to …" (operational, not dictionary, definitions).

#### REVIEW OF RELATED LITERATURE (Chapter 2)
- Intro sentence: "This chapter discusses the different related literature and studies…"
- **Related Literature/Studies**: each item is a run-in bold title in sentence case, then the review. *Literature* gives similarities and differences across sources. *Studies* cover methodology, scope and limitations, potential and technology used. In-text citations: (Author's surname, year).
- **Systems Technical Background**: run-in bold "Hardware/Software requirement." paragraphs on the technical aspects, terms and jargon, with citations.
- **Synthesis**: *Table 1. Comparison of related studies*. Columns: Feature | Title 1 | Title 2 | Title 3 | Your title, with ✔ marks. Discuss the table before it (💬). Your system should cover every feature.

#### METHODOLOGY (Chapter 3)
- Intro: "This chapter includes the design of software, systems, products, or processes, system development, system testing and evaluation, data analysis, and the implementation plan of the study."
- **Design of Software, Systems, Products, and Processes**: materials, methods and data to gather (the template points to the capstone manual for sub-topics). Expected figures: hierarchical diagram, use case diagram, GUI designs per module, fishbone diagram. Introduce each with "Figure N shows…".
- **System Development**: the software development model (Agile, Spiral, V-model…) with a figure. Then a run-in bold paragraph per stage: "**Stage 1 (name).** Discuss…".
- **System Testing**: based on objective 3 and the testing instrument (ISO 25010, done by IT experts).
- **System Evaluation**: based on objective 4 and the evaluation instrument (users, usability). **Data analysis plan**: Likert scale (Table 3) and *Table 4. Descriptive interpretation of the mean*:

  | Numerical scale | Interpretation |
  |---|---|
  | 4.51–5.00 | Excellent |
  | 3.51–4.50 | Very Good |
  | 2.51–3.50 | Good |
  | 1.51–2.50 | Fair |
  | 1.00–1.50 | Poor |

  (The template's table has typos, "1.51-2.0" and "Pair". The corrected values are shown here. Confirm with the adviser.)
- **Implementation Plan**: *Table 5. Implementation plan*. Columns: STRATEGY | ACTIVITY | PERSON INVOLVED | DURATION (e.g. approval from campus, installation, training, information distribution).

#### RESULTS AND DISCUSSION (Chapter 4)
- Introductory paragraph.
- **System Design**: answers objective 1. Screenshots of the actual system, matching the GUI designs in Ch3.
- **System Development**: answers objective 2.
- **System Testing**: IT-expert testing per ISO 25010 criterion, answering objective 3. **One table per criterion** (functional suitability, performance efficiency, reliability, security, portability, maintainability…), then an overall table. Table format: CRITERION | WEIGHTED MEAN | INTERPRETATION, with an OVERALL row in caps.
- **System Evaluation**: user evaluation of the usability sub-criteria, answering objective 4. One table per criterion, same format.
- **Implementation Results**: *Implementation results* table with the plan's columns plus REMARKS.

#### SUMMARY, CONCLUSION AND RECOMMENDATIONS (Chapter 5)
- Intro: "This section outlines the study's findings, accomplishments, conclusions, and recommendations drawn from the results."
- **Summary**: like the abstract (¶ objectives, ¶ methodology, ¶ results).
- **Conclusion**: answers objectives 1–5 in turn.
- **Recommendations**: "The researchers have identified some recommendations that the users, future developers and future researchers can use as a guide:" then a numbered list of major features not included, each elaborated.

### End matter
- **REFERENCES**: APA 6th, hanging indent, alphabetical.
- **APPENDICES** (💬 include all appendices in the capstone manual; for a proposal, the applicable ones incl. RSU forms). The template lists: 1 Relevant source code · 2 Testing and evaluation tools · 3 Sample input/output/reports · 4 User's guide · 5 Data flow diagram · 6 Screen layouts · 7 Test results (sample raw data) · 8 Photo documentation · 9 IT expert's identification card · 10 Curriculum vitae · 11 Request for title approval defense · 12 Title approval sheet · 13 Request for adviser and technical critic · 14 Program of work · 15 Program of work (Gantt chart) · 16 Request for proposal defense · 17 Proposal defense evaluation form · 18 Request for final defense · 19 Final defense evaluation form · 20 Certificate of completion · 21 Routing slip · 22 Certification from the English critic. Appendix tables cover minimum hardware/software specs, functionality, portability, and the distribution of technical and non-technical respondents.

## Standard tables and figures (from the template's lists)
Tables: 1 Comparison of related studies · 2 Economic feasibility · 3 Likert scale · 4 Descriptive interpretation of the mean · 5 Implementation plan · 6–11 Functional suitability / Performance efficiency / Reliability / Security / Portability / Maintainability test results · 12 Overall system testing results · 13 Usability evaluation results.
Figures: 1 Conceptual framework · 2 Hierarchical diagram · 3 Use case diagram · 4+ GUI designs per page/module · Fishbone diagram · Development model.

## Tense and voice
The template's sample text is in **past tense** and third person ("the study aimed to", "the researchers used", "The study was conducted…"), which fits the final manuscript. Always use "the researchers", not "we". Proposals are often written in future tense ("the study aims to"), so ask the adviser which tense they want for the proposal.
