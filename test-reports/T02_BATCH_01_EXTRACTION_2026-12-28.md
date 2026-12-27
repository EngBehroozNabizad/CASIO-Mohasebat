# T02 question extraction — Batch 01 — 2026-12-28

## Scope and source identity
- Repository target: `EngBehroozNabizad/CASIO-Mohasebat`, branch `main`.
- Batch: first 10 rows of `docs/question-archive/T02_QUESTION_BANK_56_INDEX.csv`.
- Original inputs: the two user-uploaded RAR archives.
- Extraction runtime: Linux container, libarchive 3.7.4; PDF inspection with PyMuPDF and Poppler `pdftotext` 25.06.0.
- RAR SHA-256 values match the previous archive extraction report: part 1 `52be356b7ce22b9ad54bec7c6670d3c6cd7fbcfcb6d28ecd7a169db2ef4bf9db`; part 2 `816491a8b636978303780d36d94ebc080b51a5a7f012f8bc79d0dd37fba6307f`.
- All 13 extracted PDFs were hashed; their SHA-256 values match the existing `T02_QUESTION_BANK_56_EXTRACTION.md` manifest. The PDFs used in this batch were visually reviewed at the cited page(s).

## Records extracted
| Question ID | PDF page(s) | Source answer | Initial T02 disposition |
|---|---:|---|---|
| T02-1398-Mehr-Q2 | 2 | Option 1; `Mmax=5Ph/9` | Candidate; rigid beam and internal hinge mapping required |
| T02-1398-Mehr-Q6 | 6 | Option 3; `MA=PL/7` | Candidate; confirm B/C support symbols |
| T02-1398-Mehr-Q36 | 37 | Option 2; 800×300 fails minimum width 320 mm | **Reclassified F06/T17**; geometric eligibility of RC column, not T02 |
| T02-1399-Mehr-Q4 | 4 | Option 2; left base `4PL/3`, right `5PL/3` | Candidate; top spring/truss regression added |
| T02-1399-Mehr-Q5 | 5 | Option 3; `Delta=PL^3/(7EI)` | Candidate; pinned bases and axial-rigid beam constraint |
| T02-1399-Mehr-Q6 | 6 | Option 4; `Delta_D=PL^3/(5EI)` | Candidate; rigid offset CD and pin at B |
| T02-1399-Mehr-Q17 | 17 | Option 2; ratio 15 from 14.4 and 216 kN | Candidate; direction-to-load-pattern mapping open |
| T02-1400-Mordad-Q4 | 4 | Option 3; `Delta_B=Ph^3/(20EI)` | Candidate; exact multi-level topology required |
| T02-1400-Mordad-Q5 | 5 | Option 4; `Mmax=375 kN.m` | Candidate for equilibrium postprocessor; numeric Ib/Ic absent |
| T02-1400-Mordad-Q11 | 12–13 | Option 1; 50% allowable drift | Candidate; answer-key service factor/drift rule needs source verification |

Full structured records are in `docs/question-archive/T02_BATCH_01_EXTRACTED.json`.

## Important audit finding: Q36 classification mismatch
The source PDF's printed question 36 is on PDF page 37; page 36 is printed question 35. The stem asks which of four reinforced-concrete column sections cannot be used in a special moment frame. This is a geometric eligibility/detail check, assigned to F06/T17 (the T17 geometric/minimum-dimension sub-branch), not frame analysis T02. The answer key selects option 2 (800×300 mm) and computes a minimum short dimension of 0.4×800=320 mm, so the provided 300 mm fails; this is consistent with the negative wording of the question. The erroneous T02 index row is removed from the corrected 55-row F01/T02 index.

## Source-vs-answer-key separation
- Question text, dimensions, loads and figure interpretation were transcribed from the cited original PDF pages; answer expressions/options are separately recorded from the solution portions.
- For 1400 Mordad Q11, factor 0.64 and allowable drift expression `0.0025h` are answer-key assumptions, not explicit stem data. The answer key cites clause 6-10-15 of مبحث ششم; applicable edition/source remains to be verified.
- For 1399 Mehr Q17, the answer key gives 14.4 kN for live load on the right span and 216 kN for live load on the left span. Their mapping to upward/downward shear wording remains unverified; no direction labels are assigned in the data.
- No missing numerical value or dimension was guessed.

## Executed validation
- Test: `tests/test_t02_batch01_records.py`.
- Command: `python -m unittest discover -s tests -p 'test_t02_batch01_records.py' -v`.
- Environment: Linux container, Python 3.13.5.
- Actual output: `Ran 6 tests in 0.001s`, `OK`.
- Checks: 10 unique records; required fields; explicit Q36 mismatch flag; arithmetic reconstruction of Q17 values/ratio and Q11 stiffness/drift/50% ratio; symbolic answers preserved.
- These are data-integrity and arithmetic consistency tests only. They do **not** execute T02CORE and are not solver regression or comprehensive independent engineering validation.

## Status distinction
- Written locally: JSON records, report and six-test suite.
- Actually executed: RAR extraction, SHA-256 checks, PDF text extraction and visual page review, plus 6/6 batch data tests.
- Independent validation: only listed arithmetic identities recalculated; no comprehensive engineering validation.
- GitHub registration/read-back: to be completed and documented after commit.

## Next step
Continue the next contiguous batch of matrix-linked candidates and prepare exact model-input mappings for fully specified cases. Q36 is now classified F06/T17 and excluded from T02. Resolve Q17 shear-direction mapping before using it as a solver regression oracle. Extraction-only records are not solver-tested questions.


## GitHub registration and read-back
- JSON data commit: `7b0e60947e31f1c7406301a54bf8de9b3c073b59`; read-back blob: `2d573520561105a832ae9917c60850231ff7c185`; 10 records parsed and checked.
- Test commit: `6cd635eabc5de7f0ca512583536a86ec8fbc385f`; read-back blob: `ff3ffe9b4e2a6c5defb6d30e4f1aaff93858dfa9`.
- Initial report commit: `e690941270c34d1da26b36097675b7894dbff71a`; initial read-back blob: `0c21c4360f1c2d3fac8da9be70c8b023a157feb2`.
- Session log commit: `6da91f420ceb66c8860731bde6154eb246795053`; read-back blob: `d3932ede1f59a471e76db311c82e58c38ae88dc8`.
- Workflow trigger update commit: `f7097aaa3c4feb94571e8282f3f13486dfdc88fb`; read-back blob: `7b59bd1fc322149fb984548721625ef8caec6399`.
- README current-pointer commit: `74b349054118fb515268ff14c9473fc7440954f9`; read-back blob: `fdef15c703b56d30277b92c6a82caf49ee49ca75`.
- PROJECT_STATUS commit: `b70de429f82a74c46bc6089c59ecc4596b6b3a51`; read-back blob: `d0cd1eb1702237dec5dcf7704a83a2f06caf318a`.
- Each file was fetched again from GitHub after writing; paths, expected content markers and JSON record count were confirmed. The workflow run had not yet appeared at the time of this report update; CI result is not claimed here.
- GitHub registration/read-back: **completed for all listed files**.


## GitHub Actions — CI Run #49
- Trigger commit: `f7097aaa3c4feb94571e8282f3f13486dfdc88fb`.
- Run ID: `52168446533`; Job ID: `161317623272`; workflow: T02 Host Regression; conclusion: `success`.
- Environment: GitHub Actions `ubuntu-latest`, CPython `3.13.18`.
- Actual unit-test command: `python -m unittest discover -s tests -v`; output: `Ran 159 tests in 0.149s`, `OK`.
- Actual smoke outputs: T02CHECK 3/3; T02ADV 6/6; T02EDGE 7/7; T02BENCH 5/5; T02STRESS 4/4; all corresponding scripts printed their all-passed markers.
- `py_compile` step completed successfully.
- This CI run validates the host regression suite and batch data tests. It is not a Windows emulator or physical FX-CG50 execution.


## Final classification correction — 2026-12-28
- Q36 is retained as a historical extracted record but now classified F06/T17; the original T02 index row is removed. Source page 37 shows the stem asks which section cannot be used. The answer key's option 2 and its 320mm minimum versus 300mm provided dimension are mutually consistent.
- The active F01/T02 index is now a separate 55-row artifact, including 1399 Mehr Q6 and excluding 1398 Mehr Q36. Q36 remains in the ten-record source extraction archive, not in the active T02 index.
- Q6 of 1399 Mehr remains F01/T02: the source solution uses slope-deflection and compatibility in an indeterminate frame; the old answer-key map had an incorrect T03 label and was corrected.


## Correction after visual review of 1399 Mehr Q4 — 2026-12-28
- Reopened the original answer-key PDF page 4. The solution explicitly gives the left-column base shear as 4P/3 and the right-column base shear as 5P/3; multiplying by column height L gives left base moment 4PL/3 and right base moment 5PL/3.
- The first extraction record had those two values swapped. The JSON, this report and the matrix entry have been corrected; option 2 remains the answer for the requested left base moment.
- A solver regression was added: two cantilever columns with EI=1 and unit height, an axial-only top link with EA/L=3 (matching k=3EI/L³), and top horizontal loads P=1 and 2P=2. Expected magnitudes: 4/3 and 5/3.
- These normalized values preserve the requested proportional answer; no numerical E/I/P values were attributed to the actual question.


## Solver regressions and CI for Q4 correction
- New host model test: `test_1399_mehr_q4_cantilever_columns_with_top_spring` in `tests/test_t02_question_models.py`. Normalized units E=I=L=P=1; two fixed-base columns and axial-only top link EA/L=3. Expected base moments: left=4/3 and right=5/3.
- Flat-target parity test: `test_1399_mehr_q4_flat_fx_cg50_core_matches_host` runs the same data against `calculator/fx_cg50/T02CORE.py`.
- CI Run #70: Run ID `52178116082`, Job ID `161348900538`, success; 225 unit tests OK; Q4 host model PASS; T02CHECK=3/3, T02ADV=6/6, T02EDGE=7/7, T02BENCH=5/5, T02STRESS=4/4; py_compile success.
- CI Run #72: Run ID `52178284445`, Job ID `161349434400`, success; 226 unit tests OK; both Q4 host and flat-core tests PASS; all five T02 smoke probes and py_compile successful.
- Both runs were CPython/GitHub Actions host executions, not a Windows fx-CG Manager PLUS emulator run or physical FX-CG50 run.
