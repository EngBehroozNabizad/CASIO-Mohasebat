# T02 question extraction — Batch 04 — 2026-12-28

## Scope and source identity
- Batch: index rows 31–40 from the 56-row T02 index.
- PDFs: 1402 - اردیبهشت.pdf, 1403 - آبان.pdf, 1403 - مرداد.pdf.
- SHA-256: Ordibehesht 4396dfce5403933715e5da348838d6968a39c880ae6037155f3c2983f99aa11c; Aban 0d3a2767d33ffb94dfa0b6740ed171dff1e6036218cae9caa3f183b311d87c20; Mordad c9c2ed61b7edc3a642d0299f70b01b7dddbc5d46fa42571f2f9e5221b0e2a0ba.
- Visually reviewed pages: 1402 Ordibehesht 4, 91–92; 1403 Aban 1–2 and 68–69; 1403 Mordad 1–4.

## Records extracted
| Question ID | PDF page(s) | Source answer | T02 disposition |
|---|---:|---|---|
| T02-1402-Ordibehesht-Q3 | 4 | Option 4; moments at A/B/C zero | Truss-limit logic; stable-truss assumption required |
| T02-1402-Ordibehesht-Q59 | 91 | Option 2; DeltaA=5Ph^3/(6EI) | Candidate; virtual-work displacement |
| T02-1402-Ordibehesht-Q60 | 92 | Option 3; x=3L/4 | Candidate; 45° load and zero rotation |
| T02-1403-Aban-Q1 | 1 | Option 3; DeltaC=7PL^3/(48EI) | Candidate; axial-rigid beam behavior |
| T02-1403-Aban-Q2 | 1–2 | Option 4; DeltaC=13ML^2/(22EI) | Candidate; topology needs exact transcription |
| T02-1403-Aban-Q3 | 2 | Option 2; h1/h2=1 | Candidate; column moment comparison |
| T02-1403-Aban-Q60 | 68–69 | Option 1; L/h=3/2 | Candidate; symmetric portal moment comparison |
| T02-1403-Mordad-Q1 | 1 | Option 3; DeltaB=3PL^3/(2EI) | Candidate; axial-rigid beam behavior |
| T02-1403-Mordad-Q2 | 2–3 | Answer key derives L/h=4/3 | **Options conflict**; no option selected |
| T02-1403-Mordad-Q3 | 4 | Option 4; brace force ratio 0.96 | Candidate; truss axial stiffness/direction cosines |

Full structured records: docs/question-archive/T02_BATCH_04_EXTRACTED.json.

## Important source discrepancy: 1403 Mordad Q2
The solution continuation on page 3 derives L/h=4/3. The four options visible on page 2 are 6, 4, 3 and 2; none matches 4/3. The data record preserves the solution and sets option=null. No option is guessed; this item cannot be an answer-option regression oracle until resolved.

## Source-vs-answer-key notes
- Ordibehesht Q3 is truss-limit reasoning: all loads are nodal, the source assumes a stable truss can form, and axial deformations are neglected; answer key states all three support moments are zero. Do not force an ideal infinite-axial-stiffness mechanism into the ordinary frame solver.
- Aban Q1 and Mordad Q1 neglect axial deformation; large EA is an approximation, not an exact one-DOF inextensibility MPC.
- Aban Q2 topology and left support must be transcribed from its figure before solver mapping.
- Mordad Q3 geometry: height 4m, left projection 6m, right projection 3m; brace lengths sqrt(52)m and 5m. Equal brace areas and direction cosines give 0.96.
- No missing numerical values or dimensions were guessed.

## Executed validation
- Test: tests/test_t02_batch04_records.py.
- Command: python -m unittest discover -s tests -p 'test_t02_batch04_records.py' -v.
- Environment: Linux container, Python 3.13.5.
- Actual output: Ran 13 tests in 0.001s, OK.
- Checks: 10 unique records; required fields; PDF hashes; truss-limit statement; virtual-work displacement; zero-rotation location; Aban Q1/Q2/Q3/Q60 results; Mordad Q1; Q2 discrepancy; Q3 brace-force ratio.
- These are data-integrity/answer-key arithmetic checks only. They do not execute T02CORE and are not solver regression or comprehensive independent engineering validation.

## Status distinction
- Written locally: 10 records, report and 13-test suite.
- Actually executed: PDF text extraction and visual page review, plus 13/13 data tests.
- Independently checked: listed arithmetic relations only; comprehensive engineering validation remains open.
- GitHub registration/read-back: completed after commit and content fetch verification.

## Next step
Continue final index rows 41–56. In parallel extend historical solver regression from the first passing 1402 Mehr Q1 case to additional unambiguous 2D frame cases. Keep Q2's option conflict open.


## GitHub registration and CI
- Data commit c039bc68740e5a768aa402280f2b53d88d37ede0; read-back blob e6b093af98ad1134f9b562dbf3590df228d9b6fc.
- Test commit 0364e4cec9d117bcc4a7d7a2e082f8ddc6f4be1a; read-back blob bb1db422480fbc176104f8b839f8ac1c4b131c60.
- Report commit 386a6155c7326cfa1ea70a4d036151b1513c14c2; read-back blob aa98c50e1092bcd37c2100714319fbbd0ed76ada.
- Session log commit 056f1cb60c35f5e90d99f5d5dd566724509d8fe1; read-back blob ad59186a1afc329a97ced6d1b51a7e590e811d91.
- Workflow trigger commit 9b3ebc7ee7280443e1c7f3ea0221353ada801cde.
- CI Run #59 (52172292398), Job 161329986020: success; 215 tests OK; batch 04 data tests included; T02CHECK 3/3, ADV 6/6, EDGE 7/7, BENCH 5/5, STRESS 4/4; py_compile success. Host CI only.
- All batch files were fetched back and validated.


## GitHub registration and CI
- Data commit c039bc68740e5a768aa402280f2b53d88d37ede0; read-back blob e6b093af98ad1134f9b562dbf3590df228d9b6fc.
- Test commit 0364e4cec9d117bcc4a7d7a2e082f8ddc6f4be1a; read-back blob bb1db422480fbc176104f8b839f8ac1c4b131c60.
- Report commit 386a6155c7326cfa1ea70a4d036151b1513c14c2; read-back blob aa98c50e1092bcd37c2100714319fbbd0ed76ada.
- Session log commit 056f1cb60c35f5e90d99f5d5dd566724509d8fe1; read-back blob ad59186a1afc329a97ced6d1b51a7e590e811d91.
- Workflow trigger commit 9b3ebc7ee7280443e1c7f3ea0221353ada801cde.
- CI Run #59: Run 52172292398, Job 161329986020, success; 215 tests OK; batch 04 tests included; T02CHECK 3/3, ADV 6/6, EDGE 7/7, BENCH 5/5, STRESS 4/4; py_compile success. Host CI only.
- All batch files fetched back and validated.
