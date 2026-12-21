# CBSE Class XII English Core (301): free 2027 study pack

An independent study aid, not a CBSE publication. Priorities are based on a small number of past papers. They are
probabilities, not guarantees. Study the full official syllabus. Original questions are the property of CBSE and are
credited to their source papers.

## Deliverables (09_Final_PDF/)

| File | What it is |
|---|---|
| `English_Core_301_Topicwise_Question_Bank.pdf` | Cover and contents, label meanings, colour code, marks-by-unit chart, chapter × exam table, chapter and topic priority (with backtest), Part A (every question card, chapter → topic → sub-topic, plus extra practice), Part B (solutions with the same numbers), references with URL and SHA-256 prefix |
| `English_Core_301_2027_Practice_Paper.pdf` | 80-mark practice paper in the 2026-27 CBSE design, answers and solutions, blueprint. Practice, not a prediction |
| `*_source.html` | The HTML each PDF was printed from |
| `drafts/` | Earlier builds, kept unchanged |

QA results: `08_Results/qa_report_v2.md` (latest; earlier reports are kept).

## Folder map

| Folder | Contents |
|---|---|
| `01_Previous_Year_Papers/`, `02_Sample_Papers/`, `03_Marking_Schemes/`, `04_Syllabus/` | Original downloads, never modified |
| `05_Extracted_Text/` | Text layer and OCR of every dataset page |
| `06_Question_Database/` | `questions.csv/.xlsx/.jsonl`, `stems.jsonl`, segment files, overrides, text-fix logs, gate (`paper_reconciliation.csv`), spot check, repeat candidates and the hand review (`repeat_review.csv`), `our_solutions.json`, practice sources |
| `07_Python/` | All scripts (run with `python -I <script> <root>`) |
| `08_Results/` | Statistics, priorities, backtest, sensitivity, crops, charts, practice bank, cards, 2027 paper, QA reports |
| `10_Source_Register/` | `manifest.json` (with the list of missing documents), `sources.csv` (SHA-256), `coverage_matrix.csv`, download log |

## Rerun order

Use the venv Python with `-I` and pass the project root, e.g. `python -I 07_Python/build_db.py .`

1. `download.py` – fetch papers, sample papers, marking schemes, syllabus (writes `10_Source_Register/manifest_raw.json`, `download_log.csv`)
2. `docs.py` – one id per English Core PDF; out-of-scope files marked (`07_Python/docs.json`)
3. `extract_text.py`, `ocr_dataset.py` – text layer and 300-dpi OCR
4. `segment.py` – questions, alternatives, parts
5. `build_db.py` – question database, topics, effective marks, the gate
6. `spot_check.py` – 20 random items against two independent readings
7. `repeat_candidates.py`, `repeat_review_decisions.py`, `repeat_labels.py` – R1/R2/R3/U
8. `predict.py` – statistics, priority, backtest, sensitivity
9. `ms_solutions.py` – crops of CBSE's marking scheme for each question
10. `figures.py` – figure and table crops
11. `practice_bank.py` – practice items and their checks
12. `book_data.py` – cards, difficulty, chapter map
13. `charts.py` – charts
14. `paper_2027.py` – 2027 practice paper (integer program)
15. `build_book.py` – both PDFs (`book`, `paper` or `both`)
16. `register.py` – manifest, sources, coverage matrix
17. `qa_check.py` – QA report

## Decisions

- **D1 Scope.** Only English Core (301). English Elective (001, 028, 212) and Shorthand (English) files that came in the same CBSE zips are listed in the register with `in_scope_301 = False` and never enter the dataset.
- **D2 Years.** Board papers 2016–2026 (Main and Compartment). Missing: 2017 Main and 2016 Compartment question papers (not on cbse.gov.in), 2021 Main (exam cancelled), 2021 Compartment question paper (only its marking scheme exists), 2025 Main region-3 set, marking schemes of 2017 and 2018 Compartment, 2016-17 sample-paper marking scheme (HTTP 404). All recorded in `manifest.json`.
- **D3 Dataset.** Set 1 of every region for each exam, so regional variants are compared without counting near-identical sets many times; sample papers from 2019-20 on, except the 2021-22 Term 1 sample paper (OMR multiple-choice format that no board paper shares).
- **D4 Marks.** Internal choices are split equally between alternatives before any statistic; "answer any A of B" items are scaled to the printed total. Every paper's question count and total marks match the printed paper (the gate).
- **D5 Topics.** Topics follow the 2026-27 syllabus (Flamingo prose and poetry, Vistas, reading, writing). Topics that are no longer in the syllabus (old writing tasks, note-making, the novels, dropped lessons) are kept, labelled REMOVED and shown in grey; they are never ranked.
- **D6 Repeats.** A TF-IDF script proposes candidate pairs; every pair was read and decided by hand (R1 same question, R2 same passage or task reworded, R3 same idea, or reject). The decision and reason for each pair is in `repeat_review.csv`.
- **D7 Priority.** Score = 40% recent marks share (2023-2026) + 30% share of board papers containing the topic + 20% presence in the 2026-27 sample paper + 10% unit syllabus weight, each part scaled 0-1. HIGH, MEDIUM, ADDITIONAL are thirds of the 27 ranked topics. The backtest on 2026 is weak (see `backtest_summary.json`) and the book says so.
- **D8 Solutions.** CBSE's own marking-scheme answer is cropped for each question with its page; the scheme's printed set code is checked against the paper (this caught the swapped 2026 Compartment files). Where CBSE published no scheme, "Our solution" is written from the passage or the NCERT text and checked by hand. English answers cannot be checked by a computer algebra system, so practice answers are checked by script in other ways: the quoted evidence must be in the source passage, vocabulary answers must be in the stated paragraph, MODIFIED answers must contain the value points of CBSE's scheme, and writing tasks must contain the format elements within the word limit.
- **D9 Difficulty.** Rule in `book_data.py` and in Section 2 of the book (marks, type and share of higher-order items).
- **D10 2027 paper.** Sections A and B: the latest board questions (ACTUAL) on one side of each choice and NEW writing tasks on the other. Section C: chosen by `scipy.optimize.milp` to maximise priority, with each literature part within 2 marks of its syllabus weight and at least 4 NEW and 3 MODIFIED short answers. It is practice, not a prediction.
- **D11 Files.** Originals are never changed; scripts and configs were backed up before edits (`*.v1.backup.*`); outputs get a `_v2`, `_v3` suffix instead of overwriting; earlier PDFs are in `09_Final_PDF/drafts/`. The marking-scheme crops are printed in greyscale at lower JPEG quality to keep the bank's size down; the originals in `08_Results/solution_crops/` are untouched.

## Known limits

- Old scanned papers were read by OCR; a few cards keep small reading errors such as "(ij)" for "(i)". Each card links to the original paper.
- A marking-scheme crop covers a whole question, so the book prints it once and points to it from the other parts.
- The question bank is large (over 1,000 pages, about 80 MB) because it includes CBSE's marking-scheme pages as images.
