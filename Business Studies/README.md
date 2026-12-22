# CBSE Class XII Business Studies (054): 2027 study pack

Independent study aid, not a CBSE publication. Priorities are based on a small number of past papers. They are probabilities, not guarantees.
Study the full official syllabus. Original questions are the property of CBSE and are credited to their source papers.

## Deliverables (09_Final_PDF/)
* `Business_Studies_054_Topicwise_Question_Bank.pdf`: labels, colour code, marks-by-unit chart, chapter x exam table, chapter/topic priorities
  with backtest; Part A every distinct question chapter -> topic -> sub-topic (numbered Q chapter.topic.n, source line linked to the official
  CBSE file, repeat label, priority, difficulty colour, figure crops, "also asked" list) with extra practice per topic; Part B solutions with the
  same numbers; references with URL and SHA-256 prefix.
* `Business_Studies_054_2027_Practice_Paper.pdf`: 34 questions / 80 marks (20x1, 4x3, 6x4, 4x6, 6 internal choices), answers, blueprint.
* `*_source.html` next to each PDF is the HTML it was printed from. A rerun never overwrites: a `_v2`, `_v3` suffix is added.

## Data
* `10_Source_Register/`: manifest.json (all files used with SHA-256, missing items, excluded files), sources.csv, coverage_matrix.csv, download_log.csv.
* `06_Question_Database/`: questions.csv / .xlsx / .jsonl (4,375 question alternatives from 128 papers, 27 exams: 19 board exams 2016-2026 and
  8 sample papers 2020-21 to 2026-27), questions_families.csv, repeat_candidates.csv, repeat_decisions.csv, repeat_review.csv, question_repeats.csv,
  spot_check_20.csv, text_fixes.csv / word_fixes.csv / class_fixes.csv / text_fix_log.csv (every hand correction with evidence).
* `08_Results/`: statistics, priorities.csv, chapter_priority.csv, backtest.json, sensitivity.csv, practice_bank.csv, paper_2027*.csv, charts, crops, qa_report.json.
* `drafts/`: working files and review worksheets, kept.

## Rerun order (python -I 07_Python/<script>.py <root>, venv with pymupdf, pandas, scikit-learn, scipy, matplotlib, sympy, Pillow; tesseract; google-chrome)
make_targets, download, register, register_out, extract_text, margin_numbers, segment, ms_segment, ms_match, reocr_lines, build_db, spot_check,
families, repeat_review, stats, predict, charts, crops, practice_bank (imports practice_items), paper_2027, build_book, qa.

## Decisions
* Only code 054 enters the dataset. Urdu (263) versions, Hindi-only marking schemes, duplicates and other subjects are listed in
  10_Source_Register/excluded_files.csv. Missing official files (for example 2016 Compartment, 2018 Compartment marking scheme, 2020 Main,
  2021 Main which was cancelled, sample papers before 2020-21) are listed in manifest.json "missing"; nothing was substituted.
* Gate: a paper enters the dataset only if its question count and marks total match the printed values. Papers that failed are kept out
  (06_Question_Database/papers_failing_gate.csv). For each exam, statistics use one representative paper per series.
* Text: PDF text layer where usable, else Tesseract OCR. Glyph loss found by comparing text layer and OCR was fixed only from the page image;
  every fix is logged. Printed misspellings are kept as printed.
* Internal choices: marks split equally between alternatives. Sample papers are compared with the board exam of the same session.
* Repeats: candidate pairs from TF-IDF cosine (raw >= 0.45, normalised >= 0.55) or containment >= 0.5. Every pair in the review band
  (raw cosine >= 0.6, containment >= 0.7 or normalised cosine >= 0.55) was decided by hand (R1 exact, R2 modified, R3 concept, U unrelated);
  batch D also covers below-band pairs where a family was not yet R1/R2. 934 below-band pairs were not decided one by one: 925 of them join
  families that are already R1/R2, so their labels cannot change; a random residual sample of 40 is in repeat_residual_sample.csv (16 were
  R1/R2), so some below-band repeats may be missed. Numbers are in repeat_summary.json.
* Priority score = 0.40 recent marks share + 0.30 share of board exams containing the topic + 0.20 share in the 2026-27 sample paper +
  0.10 syllabus unit weight; thirds give HIGH / MEDIUM / ADDITIONAL. Backtest on 2026 and weight sensitivity are in 08_Results.
* Chapter map: no textbook was named, so chapters, topics and sub-topics follow the CBSE 2026-27 syllabus (07_Python/topics.json).
* Difficulty: Hard if marks >= 5, or 3-4 marks with over 350 characters; Easy if 1 mark or less, not Assertion-Reason or two statements,
  under 250 characters; else Moderate.
* Solutions: the CBSE marking-scheme crop (with page) for the question or, failing that, for the same question in another set. Where no
  marking scheme answer exists or was matched (140 of 1,756 cards, mostly 2018 Compartment and some sample papers), the book says
  "official solution not available" and writes nothing in its place. Practice-item answers were checked by script (MCQ key, numeric
  recomputation, required points present); see check_result.
* 2027 paper: SciPy MILP over the practice bank plus ACTUAL 2023-2026 board questions that have a marking-scheme answer; maximises topic
  priority (+0.05 for NEW/MODIFIED), at most 2 items per topic and 1 per repeat cluster, unit groups within +-2 of the syllabus marks.
  It is practice, not a prediction.
* Known limitation: marking-scheme crops are cut from answer-block boundaries found by script, so a crop can include the first lines of the
  next question's reprint, or a long answer block. The page number given with each crop lets you check the original.
* The superseded first render of the question bank (disclaimer box split across a page break) is kept in drafts/superseded_pdfs/.
