# T02 question extraction — Batch 02 — 2026-12-28

## Scope and source identity
- Batch: index rows 11–20 from docs/question-archive/T02_QUESTION_BANK_56_INDEX.csv.
- PDFs: 1401 - دی.pdf, 1401 - شهریور.pdf, 1402 - اسفند.pdf.
- SHA-256 values match the existing 13-PDF manifest: Dey 2d97925f2c2ec1aa086dffb590aa4e1e15c6a1c6eac86130206bdcf955580aa9; Shahrivar cc3a6eb42978d7ca35ec415c81165161f4d4adc93075c8eb071bc853cafb18aa; Esfand 15c15ec78dac9cda4f11d31aad14836f87827a3d4a4318a9e342a3e8279bac6a.
- Visually reviewed pages: Dey 6–7, 10, 98–99, 100; Shahrivar 4–8; Esfand 37–38.

## Records extracted
| Question ID | PDF page(s) | Source answer | Current 2D T02 disposition |
|---|---:|---|---|
| T02-1401-Dey-Q4 | 6–7 | Option 2; max 2Ph^3/(9EI) | Candidate; rigid two-level topology/hinges |
| T02-1401-Dey-Q6 | 10 | Option 1; MB=3Ph/8 | Candidate; inclined member/restraints |
| T02-1401-Dey-Q59 | 98–99 | Option 2; EIc/EIb=2 | Candidate; symmetric stiffness ratio |
| T02-1401-Dey-Q60 | 100 | Option 4; MC=15 kN.m | Candidate for equilibrium postprocessor |
| T02-1401-Shahrivar-Q3 | 4 | Option 4; MB=PL/3 | Candidate; beam/intermediate support/load arm |
| T02-1401-Shahrivar-Q4 | 5–6 | Option 2; Delta=5PL^3/(36EI) | Outside current 2D engine; 3D grillage |
| T02-1401-Shahrivar-Q5 | 7 | Option 4; RDy=2150 kN | Candidate for equilibrium postprocessor; pin-ended truss AE |
| T02-1401-Shahrivar-Q6 | 8 | Option 1; Delta=2Ph^3/(15EI) | Candidate; rigid beam and central hinge |
| T02-1402-Esfand-Q56 | 37 | Option B; MA=PL/3 | Candidate; symmetry and rigid offsets |
| T02-1402-Esfand-Q57 | 38 | Option D; x=2L/3 | Candidate; rigid top beam and unequal stiffness |

Full structured records: docs/question-archive/T02_BATCH_02_EXTRACTED.json.

## Scope finding
1401 Shahrivar Q4 is a three-dimensional intersecting-beam/grillage problem with vertical displacement response and negligible torsional stiffness. Current T02 is a 2D frame engine; this item is explicitly excluded rather than forced into a 2D model.

## Source-vs-answer-key notes
- Dey Q4 answer key distinguishes displacement at B and D; maximum at requested story level is 2Ph^3/(9EI) (option 2), while the other level has Ph^3/(9EI).
- Dey Q59 solution continues onto page 99; final ratio is EIc/EIb=2.
- Dey Q60 uses the given 100 kN.m end moment at E; equilibrium gives MC=15 kN.m. Exact distributed-load location/direction still needs to be encoded from the figure for a full model.
- No missing numerical values or dimensions were guessed.

## Executed validation
- Test: tests/test_t02_batch02_records.py.
- Command: python -m unittest discover -s tests -p 'test_t02_batch02_records.py' -v.
- Environment: Linux container, Python 3.13.5.
- Initial run: 9 passed, 1 failed because an assertion searched for literal 3D while the Persian record used «فضایی». The assertion was corrected; no source record or engineering value changed.
- Final actual output: Ran 10 tests in 0.001s, OK.
- Checks: 10 unique records; required fields; grillage exclusion; Dey Q6 moment distribution; Dey Q59 stiffness ratio; Shahrivar Q4 equivalent stiffness; Shahrivar Q5 equilibrium; Shahrivar Q6 equivalent stiffness; Esfand Q56 carry-over; Esfand Q57 zero-displacement ratio.
- These are data-integrity/answer-key arithmetic checks only; they do not execute T02CORE and are not solver regression or comprehensive independent engineering validation.

## Status distinction
- Written locally: 10 structured records, report and 10-test suite.
- Actually executed: PDF text extraction and visual page review, plus final 10/10 tests.
- Independently checked: listed arithmetic relations only; comprehensive engineering validation remains open.
- GitHub registration/read-back: completed after commit and content fetch verification.

## Next step
Continue the next index batch and map exact inputs for clear 2D cases. Keep the 3D grillage item outside current T02.


## GitHub registration and CI
- Data commit f0080ba1a755d21824aa6705955c23436ca303bf; read-back blob 556d93224fb1de35d12dfee649100baefed66e3b.
- Test commit 66292ca8f7ee42711c5ffa80a40bb28059ed6376; read-back blob 02f489b1006653b0855e092126fab0d0581a190a.
- Report initial commit ced1b8414070c2a61bb16a59a8e7913b95a24740; read-back blob 770333942f90203cf9cfeb5fb07a6165d2a8bba0.
- Session log commit 2151e9e2d70b280761b223beeeb473fb484f77b9; read-back blob cfbf2d85564da0d54b6ca24f12c04503d054f2ed.
- Workflow trigger commit 5bc7454adea195d83eaff4dd1c9693d0b302e981; read-back blob 1db3632ffd634d58547c0583c05fe6fac0eef8d6.
- CI Run #50: Run ID 52169581860, Job ID 161321298926, success; 169 tests OK; T02CHECK 3/3, T02ADV 6/6, T02EDGE 7/7, T02BENCH 5/5, T02STRESS 4/4; py_compile success. Host CI only.
- All listed files were fetched from GitHub after writes and content markers/JSON count verified.


## GitHub registration and CI
- Data commit f0080ba1a755d21824aa6705955c23436ca303bf; read-back blob 556d93224fb1de35d12dfee649100baefed66e3b.
- Test commit 66292ca8f7ee42711c5ffa80a40bb28059ed6376; read-back blob 02f489b1006653b0855e092126fab0d0581a190a.
- Report initial commit ced1b8414070c2a61bb16a59a8e7913b95a24740; read-back blob 770333942f90203cf9cfeb5fb07a6165d2a8bba0.
- Session log commit 2151e9e2d70b280761b223beeeb473fb484f77b9; read-back blob cfbf2d85564da0d54b6ca24f12c04503d054f2ed.
- Workflow trigger commit 5bc7454adea195d83eaff4dd1c9693d0b302e981.
- CI Run #50: Run 52169581860, Job 161321298926, success; 169 tests OK; T02CHECK 3/3, ADV 6/6, EDGE 7/7, BENCH 5/5, STRESS 4/4; py_compile success. Host CI only.
- All files fetched back from GitHub and content/JSON count verified.
