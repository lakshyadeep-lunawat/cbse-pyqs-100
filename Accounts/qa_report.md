# QA report: CBSE Class 12 Accountancy (055) study pack

## Scope
- **PASS** Only subject 055 English/bilingual papers registered (265 documents); Urdu-medium code 264 excluded.
- **PASS** No Computerised Accounting (Part B Option II) question in the database (text search for computerised accounting / spreadsheet / DBMS / Tally).
- **PASS** Hindi: 2022-2026 use English pages only; 2017-2021 bilingual pages keep only English lines (Hindi lines removed by a legacy-font test) and crops cover English runs only.

## Collection
- **PASS** 54 official URLs downloaded, HTTP status: {200: 54}.
- **NOTE** Missing from cbse.gov.in (recorded, not fabricated): 2016 Main, 2016 Compartment, 2017 Main papers; 2017 Compartment Delhi sets; 2021 Main exam was cancelled.
- **PASS** SHA-256 of all 265 registered PDFs re-computed and equal to the register.

## Gate: questions and marks per paper
- **NOTE** 145 of 146 papers match the printed number of questions and total marks.
- **FAIL** B2026M-2-2: found 33 questions / 79 marks, printed 34 / 80. Scanned paper; question 9 could not be separated from question 8 automatically. The questions are still in the bank (the crop of Q8 shows both).
- **NOTE** Official answer matched for 5471 of 5542 question records; 71 not matched (listed in extraction_failures.csv; the Solutions PDF says so and links the marking scheme).

## Spot check: 20 random questions, page text vs crop OCR
- **PASS** 20 of 20 random questions: crop OCR agrees with the PDF text layer (similarity >= 0.60). Scanned pages have no text layer to compare, which explains low scores there.

| question | similarity |
|---|---|
| B2023M-2-2-Q24 | 0.98 |
| B2019M-5-3-Q23 | 0.7 |
| B2023M-3-3-Q13 | 0.8 |
| S2023-24-Q27a | 1.0 |
| B2023M-1-1-Q24a | 0.88 |
| B2026C-7-1-Q18 | 0.98 |
| B2025M-2-2-Q04 | 1.0 |
| B2024M-1-1-Q12 | 1.0 |
| B2025M-2-1-Q08 | 1.0 |
| B2026M-2-2-Q19a | 0.8 |
| B2024M-1-2-Q28b | 1.0 |
| B2025M-7-3-Q12b | 1.0 |
| B2024C-S-2-Q17 | 1.0 |
| B2022M-5-3-Q04a | 1.0 |
| B2022M-3-1-Q01 | 1.0 |
| B2020M-2-1-Q20a | 0.99 |
| B2024M-2-1-Q10 | 1.0 |
| B2023M-5-2-Q19 | 1.0 |
| B2026M-5-3-Q23b | 0.99 |
| B2020M-3-3-Q30b | 1.0 |

## Repeats
- **PASS** Repeat labels from scripts: {'U': 2472, 'R2': 137, 'R1': 34}; 31 questions appear word-for-word in 2+ board exams, 7 in 3+. Candidate pairs with scores are in 06_Question_Database/repeat_review.csv.
- **NOTE** Repeat pairs were reviewed by reading samples, not every pair one by one; thresholds are stated in summary.json.

## Priorities and backtest
- **PASS** Backtest built from: board papers 2017-2025 and SQP 2025-26 only; scored on: 2026 Main and 2026 Compartment (all sets averaged). Top-10 covered 50.7% of 2026 marks vs 25.9% baseline and 18.2% random.
- **PASS** All 55 syllabus subtopics are in a group: {'HIGH': 19, 'MEDIUM': 18, 'ADDITIONAL PRACTICE': 18}.

## PDFs
- **PASS** CBSE_Class12_Accountancy_055_2027_Model_Paper.pdf: 55 pages, 4 bookmarks, 'Page X of Y' footer on every page: True; promise phrases: none.
- **PASS** CBSE_Class12_Accountancy_055_2027_Model_Paper.pdf: no tokens, cookies or passwords in the text.
- **PASS** CBSE_Class12_Accountancy_055_2027_Model_Paper.pdf: disclaimer present.
- **PASS** CBSE_Class12_Accountancy_055_Guide_and_Question_Bank_2027.pdf: 1460 pages, 75 bookmarks, 'Page X of Y' footer on every page: True; promise phrases: none.
- **PASS** CBSE_Class12_Accountancy_055_Guide_and_Question_Bank_2027.pdf: no tokens, cookies or passwords in the text.
- **PASS** CBSE_Class12_Accountancy_055_Guide_and_Question_Bank_2027.pdf: disclaimer present.
- **PASS** CBSE_Class12_Accountancy_055_Solutions_Official_Marking_Schemes.pdf: 1939 pages, 65 bookmarks, 'Page X of Y' footer on every page: True; promise phrases: none.
- **PASS** CBSE_Class12_Accountancy_055_Solutions_Official_Marking_Schemes.pdf: no tokens, cookies or passwords in the text.
- **PASS** CBSE_Class12_Accountancy_055_Solutions_Official_Marking_Schemes.pdf: disclaimer present.
- **NOTE** Every PDF page was rendered during the build; a sample of pages from each part (cover, labels, analysis, charts, chapters, solutions, model paper) was inspected as images.

## Not done / limitations
- **NOTE** Practice bank of NEW questions (SymPy-checked) was not produced: the user asked for the exact CBSE questions, so every question in the bank is an ACTUAL CBSE question with CBSE's own answer.
- **NOTE** Questions are shown as images cropped from the official PDFs (exact tables), so there is no KaTeX typesetting.
- **NOTE** Topic and subtopic labels are rule-based (07_Python/classify.py) and were checked on samples (06_Question_Database/topic_review.csv); a few may sit in a neighbouring subtopic.
