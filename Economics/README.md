# CBSE Class XII Economics (030): free study pack for the 2027 board exam

This is an independent study aid, not a CBSE publication. Priorities are based on a small number of past papers. They are probabilities, not guarantees. Study the full official syllabus. Original questions are the property of CBSE and are credited to their source papers.

## Deliverables

| File | What it is |
|---|---|
| `09_Final_PDF/Economics_030_Topicwise_Question_Bank.pdf` | Cover and contents, labels, colour codes, unit chart, chapter × exam table, priorities (with backtest and sensitivity), Part A questions by chapter → topic → sub-topic with practice items, Part B solutions, references |
| `09_Final_PDF/Economics_030_2027_Practice_Paper.pdf` | 80-mark paper in the 2026-27 sample-paper pattern, answers and solutions, blueprint table |
| `06_Question_Database/questions.csv`, `.xlsx`, `.jsonl` | Every extracted question (5,555 records), with paper, year, session, section, number, sub-part, choice group, unit, topic, concept, type, marks, LaTeX text, page and has_figure |
| `10_Source_Register/manifest.json`, `sources.csv`, `coverage_matrix.csv` | Every downloaded file with SHA-256, and what is missing |
| `09_QA/qa_report.json` | Result of the final QA script |

A `_source.html` file sits next to each PDF. It is the HTML that was printed.

## Rerun order

Run every script that reads downloaded data with `python3 -I <script> /mnt/project-files/CBSE_Economics_Research`. Use the absolute root, because a relative `.` root fails.

1. `make_targets.py` → `download.py` → `register.py` (downloads, `07_Python/docs.json`)
2. `extract_text.py` → `ocr_merge.py` → `vocab.py` → `vocab_wordfreq.py` (text layer and OCR, English-line vocabulary)
3. `segment.py` → `classify.py` (imported) → `extract_questions.py` (questions, gate in `06_Question_Database/paper_reconciliation.csv`)
4. `text_quality.py` (flags unreliable text) → `spot_check.py` (20 random records; verdicts in `spot_check_visual.csv`)
5. `register_outputs.py` (manifest, sources, coverage matrix)
6. `analyze.py` (repeats, statistics, sample paper vs board) → `predict.py` (priorities, backtest, sensitivity) → `charts.py`
7. `ms_segment.py` → `ms_map.py` (link each question to its marking-scheme answer)
8. `book_data.py` (question cards, difficulty) → `ms_crops.py` (answer and question crops) → `verify_own_solutions.py` → `chapter_map.py` → `verify_practice_bank.py`
9. `paper_2027.py` (optimiser) → `build_book.py <root> both` (both PDFs; an existing PDF is never overwritten, a `_v2` suffix is added) → `qa_check.py`

`keywords_patch_v3.py`, `keywords_patch_v4.py` and `07_Python/oneoff/migrate_pair_keys.py` were run once. Their results are in `topics.json` and `repeat_manual_decisions.csv`.

Python packages: pymupdf, pandas, openpyxl, sympy, scikit-learn, matplotlib, numpy, pillow, wordfreq, pulp with highspy (HiGHS solver). It also needs Tesseract (eng) and Google Chrome. KaTeX is vendored in `07_Python/vendor/katex`.

## Decisions taken

- **Scope.** Only subject 030, question-paper code 58, in English. Excluded: the Punjabi and Urdu versions (226/251), the Hindi marking schemes and the Biology files (57) found inside the 2023 compartment archive.
- **Missing documents, recorded and not invented.** CBSE returned HTTP 404 for the following:
  - 2016 Compartment question paper.
  - 2016 Main and Compartment marking schemes.
  - 2017 Main question paper and marking scheme.
  - 2020 Main marking scheme.
  - 2021 Main was not held (COVID).
  - The 2023 Compartment archive holds only Biology.

  See `coverage_matrix.csv`.
- **Gate.** All 147 question papers match their printed question count and total marks. 2021-22 Term 1 has 60 MCQs, of which 50 are attempted, for 40 marks, so each counts 0.8 marks, as printed.
- **Hindi text.** In 2022 and later, whole Hindi pages are dropped. In 2016–2021 the Hindi text layer uses a legacy font. Its lines are dropped by an English-vocabulary test, and the wordfreq list is used only for short option lines on text-layer pages, because using it globally let 6,541 OCR'd Hindi lines through.
- **Text typed from page images.** 34 fixes were typed from page images and are logged in `text_fixes.csv`, with their sources in `text_fixes_manual.json`. A fix reaches another set only if its stem matches and the option labels agree.
- **Questions whose text may be unreliable.** These are shown in the book as a picture cut from the paper, page given. They are flagged by `text_quality.py` for tables, figures, missing words, OCR noise, OCR-misread labels and lost blanks.
- **Spot check.** 20 random records were compared by eye with their page crops.
  - 16 matched.
  - 4 had errors: one garbled OCR, one with misread option labels, one with a lost blank, one with repeated letters.
  - All 4 were typed again or flagged. The two error kinds that a script can catch (misread labels, lost blanks) became new flags.
  - The remaining records were not all checked by eye, so some small text errors may remain. The page crop is the authority.
- **Repeats.** 354 candidate pairs (same chapter, different exams, cosine ≥ 0.55 after masking numbers and shared assertion-reason wording) were each read side by side and decided by hand.
  - R1 means the same wording and data.
  - R2 means changed data, verb, situation or sub-part.
  - R3 means the same sub-topic and type in another exam.
  - The decisions are keyed to the question text, not to item numbers. When text fixes shifted the item numbers, 91 pairs that involve 2020 Main were read again.
- **Topics.** There are 8 chapters (syllabus units) and 37 topics. Micro (now in Class XI), Poverty and Infrastructure are marked removed and left out of Part A. The chapter map follows the CBSE 2026-27 syllabus, because no textbook was named.
- **Priority model.** The score is made of:
  - 40% recency-weighted marks share,
  - 30% the number of board exams since 2020 (12 exams) that contain the topic,
  - 20% presence in the 2026-27 sample paper,
  - 10% unit weight.

  Topics are split into thirds, and chapters are ranked by recent marks share.
  - Backtest on 2026: the top 10 topics covered 51.0% of the marks, against 50.4% for a naive baseline and about 27% at random. So the model is only marginally better than "most marks so far".
  - All 7 weight sets in the sensitivity check gave the same backtest top 10. This was verified, not a bug.
- **Solutions.**
  - 1,831 cards show CBSE's own marking-scheme answer, cropped with its page number. Crops run to the next answer and are cut at a blank row when tall.
  - 248 cards (mainly 2020 Main and 2016 Main, which have no published scheme) have "Our solution". Of these, 65 SymPy checks verify every number. The theory answers follow the syllabus and are not machine-checked.
- **Difficulty.**
  - Hard: 5–6 marks, or a numerical or diagram question of 3 marks or more.
  - Easy: 1-mark recall.
  - Moderate: everything else.
- **Practice bank.** 69 items: 10 ACTUAL, 12 MODIFIED and 47 NEW. A script checks every answer: SymPy for numbers, and for MCQs the key and the option.
- **2027 paper.**
  - An integer program (PuLP with HiGHS) maximises the topic priority score.
  - It follows the 2026-27 sample-paper pattern, with an OR in one 3-, one 4- and one 6-mark question per section. The two sides of an OR come from the same chapter but cover different topics.
  - It holds each chapter within 2 marks of its syllabus weight, and it includes at least 12 bank items.
  - Board questions are used only if their text ends cleanly.
  - It is practice, not a prediction.
- **Drafts.** Earlier versions of changed scripts and files are in `drafts/`. No original download was modified.
