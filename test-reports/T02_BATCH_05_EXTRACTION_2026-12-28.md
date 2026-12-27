# T02 question extraction — Batch 05 — 2026-12-28

## Scope and source identity
- Final index rows 41–56 (16 records).
- PDFs: 1403 Mordad, 1404 Dey, 1404 Khordad, 1405 Aban.
- SHA-256: Mordad c9c2ed61b7edc3a642d0299f70b01b7dddbc5d46fa42571f2f9e5221b0e2a0ba; Dey bab5944d319426c166033800776b2deb24f165047f9d6c63b0330b615011cd49; Khordad 0452dd1e8177d055148b7a4597a5087485d5f70734623dd45bef1dbe4683699a; Aban 2945ddb67f0b881c317bf0ac43d5692f8460e09809fd9e2ccbf768f55a5e7f27.
- Visually reviewed pages: Mordad 97–98; Dey 12 and 79–84; Khordad 2–5, 44–46 and 84–85; Aban 25–31.

## Records extracted
| Question ID | PDF page(s) | Source answer | T02 disposition |
|---|---:|---|---|
| 1403 Mordad Q59 | 97 | Option 3; qL/P=4 | Beam support moment cancellation |
| 1403 Mordad Q60 | 98 | Option 4; 7PL^3/(12EI) | Central column/diagonal frame |
| 1404 Dey Q9 | 12 | Option 4; dead-load deflection 20.99mm | Beam serviceability/code check |
| 1404 Dey Q56 | 79 | Option 3; 2M0L^2/(3EI) | Central hinge/displacement |
| 1404 Dey Q57 | 80–81 | Option 1; qL^2/72 | Portal end moment |
| 1404 Dey Q58 | 82 | Option 2; qL^4/(64EI) | Rigid beam/internal hinge |
| 1404 Dey Q59 | 83 | Option 4; qL^3/(120EI) | Rigid member rotation |
| 1404 Dey Q60 | 84 | Option 3; 4PL/3 | Inclined axial member/frame moment |
| 1404 Khordad Q2 | 2–3 | Option 4; 11PL/56 | Continuous beam symmetry |
| 1404 Khordad Q3 | 4–5 | Option 1; qL^2/24 | Symmetric square frame |
| 1404 Khordad Q34 | 44–46 | Option 4; PL^3/(3EI) | Determinate frame/virtual work |
| 1404 Khordad Q60 | 84–85 | Option 3; By=7M/(16L) | Inclined frame/reaction |
| 1405 Aban Q16 | 25–26 | Option 1; |MA/MC|=5 | Continuous beam moment ratio |
| 1405 Aban Q18 | 27–28 | Option 3; 19PL^3/(2EI) | Multi-storey rigid-beam frame |
| 1405 Aban Q19 | 28–29 | Option 1; I2/I1=1.5 | L-frame stiffness ratio |
| 1405 Aban Q20 | 29–31 | Option 3; Ex=6M/(7L) | Internal-hinge frame/reaction |

Full structured records: docs/question-archive/T02_BATCH_05_EXTRACTED.json.

## Source-vs-answer-key notes
- Dey Q9 is a serviceability check. Answer key cites مبحث ششم 1398, clause 6-1-5-2-1 and D+0.5S; applicable exam edition must be verified before coding the regulatory check.
- Dey Q60 uses an inclined axial member with stated equivalent EA; preserve direction cosines and axial stiffness.
- Khordad Q60 explicitly asks for vertical support reaction at B; answer key derives By=7M/(16L).
- Several questions neglect axial deformation or assume rigid members; large EA is an approximation unless an exact compatible constraint is available.
- No missing numerical values or dimensions were guessed.

## Executed validation
- Test: tests/test_t02_batch05_records.py.
- Command: python -m unittest discover -s tests -p 'test_t02_batch05_records.py' -v.
- Environment: Linux container, Python 3.13.5.
- Actual output: Ran 19 tests in 0.001s, OK.
- Checks: 16 unique records; required fields; four PDF hashes; qL/P ratio; diagonal-frame displacement; serviceability calculation; hinge displacement; end moment; rigid-member rotation; inclined-member moment; continuous-beam moment; square-frame mid-member moment; determinate-frame displacement; support reaction; end-moment ratio; multistorey displacement; stiffness ratio; hinge-frame reaction.
- These are data-integrity/answer-key arithmetic checks only. They do not execute T02CORE and are not solver regression or comprehensive independent engineering validation.

## Status distinction
- Written locally: 16 records, report and 19-test suite.
- Actually executed: PDF text extraction and visual page review, plus 19/19 data tests.
- Independently checked: listed arithmetic relations only; comprehensive engineering validation remains open.
- GitHub registration/read-back: completed after commit and content fetch verification.

## Next step
Commit/read-back the final 16 records and reports, then update the Master. Prioritize exact model-input mapping and solver regression for clear 2D cases; extraction tests are not solver tests.


## GitHub registration and CI
- Data commit aa4ac7c4070a19cb55edce23cde1968e8c3826f2; read-back blob e9c718d2d0b3a66e8fa9bbda40578ecdce423331.
- Test commit 0ac367ad0b18245445d0bce4b0a96af25672e2c9; read-back blob 60082b24d13272d84c31a512153f775acbca6f83.
- Report commit 229d8904d90560d0b98044ee9805607de55f5cbd; read-back blob 82cb73013626fb8145baff73df648ff51a08d80a.
- Session log commit 227b0faa8154b09fdc2edd49d3458955a8210f3e; read-back blob c10fa1a4118355f8ed09a117b034662ee622893d.
- Workflow trigger commit 426bc17aea01cec8ea0dcd9f44e39625f038d8ea; read-back blob 1db3632ffd634d58547c0583c05fe6fac0eef8d6.
- CI Run #59 (52172292398), Job 161329986020: success; 215 tests OK; batch 05 data tests included; all T02 smoke probes and py_compile success. Host CI only.
- All files fetched back from GitHub; 16 JSON records parsed and checked.


## GitHub registration and CI
- Data commit aa4ac7c4070a19cb55edce23cde1968e8c3826f2; read-back blob e9c718d2d0b3a66e8fa9bbda40578ecdce423331.
- Test commit 0ac367ad0b18245445d0bce4b0a96af25672e2c9; read-back blob 60082b24d13272d84c31a512153f775acbca6f83.
- Report commit 229d8904d90560d0b98044ee9805607de55f5cbd; read-back blob 82cb73013626fb8145baff73df648ff51a08d80a.
- Session log commit 227b0faa8154b09fdc2edd49d3458955a8210f3e; read-back blob c10fa1a4118355f8ed09a117b034662ee622893d.
- Workflow trigger commit 426bc17aea01cec8ea0dcd9f44e39625f038d8ea; read-back blob 1db3632ffd634d58547c0583c05fe6fac0eef8d6.
- CI Run #59: Run 52172292398, Job 161329986020, success; 215 tests OK; batch 05 tests included; all T02 smoke probes and py_compile success. Host CI only.
- All files fetched back; 16 JSON records parsed and checked.
