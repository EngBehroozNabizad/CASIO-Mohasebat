# T02 question extraction — Batch 03 — 2026-12-28

## Scope and source identity
- Batch: index rows 21–30 from the 56-row T02 index.
- PDFs: 1402 - اسفند.pdf, 1402 - مهر.pdf, 1402 - اردیبهشت.pdf.
- SHA-256 values match the existing 13-PDF manifest: Esfand 15c15ec78dac9cda4f11d31aad14836f87827a3d4a4318a9e342a3e8279bac6a; Mehr c7d731dce4937482207ded9994259233dea5700f52d143c217a8f6d4da0573d2; Ordibehesht 4396dfce5403933715d5da348838d6968a39c880ae6037155f3c2983f99aa11c.
- Visually reviewed pages: Esfand 38–41; Mehr 1–2 and 31–33; Ordibehesht 1–3.

## Records extracted
| Question ID | PDF page(s) | Source answer | 2D T02 disposition |
|---|---:|---|---|
| T02-1402-Esfand-Q58 | 38–39 | Option 1; max beam moment 3PL/16 | Candidate; joint equilibrium and moment envelope |
| T02-1402-Esfand-Q59 | 39–40 | Option 4; RC=(5-3α)P/2 | Candidate; compatibility and reaction recovery |
| T02-1402-Esfand-Q60 | 41 | Option 2; variable-section statement | BMD interpretation, not standalone numeric solve |
| T02-1402-Mehr-Q1 | 1 | Option 4; MA=-M/7 | Candidate; L-frame slope-deflection |
| T02-1402-Mehr-Q2 | 1–2 | Option 1; frame B max drift greater than A | Candidate; compare frames/story drift |
| T02-1402-Mehr-Q58 | 31 | Option 1; P1=5P/4 | Candidate; superposition |
| T02-1402-Mehr-Q59 | 32 | Option 2; x=5L/6 | Candidate; zero midpoint deflection |
| T02-1402-Mehr-Q60 | 32–33 | Option 2; Δ1/Δ2=4 | Candidate; compare configurations |
| T02-1402-Ordibehesht-Q1 | 1–2 | Option 3; Δ=2Ph^3/(27EI) | Candidate; rigid roof and unequal column heights |
| T02-1402-Ordibehesht-Q2 | 3 | Option 1; ΔC=PL^3/(3EI) | Candidate; virtual-work displacement |

Full structured records: docs/question-archive/T02_BATCH_03_EXTRACTED.json.

## Source-vs-answer-key notes
- Esfand Q58 checks joint end moments and then the section under the point load; maximum is 3PL/16, not the support moment PL/8.
- Esfand Q59 gives RC=(1/2)(5-3α)P with vertical reaction at B prescribed as αP.
- Esfand Q60 is a conceptual inference from a symmetric BMD; answer key selects the variable-section statement. Treat as BMD interpretation, not a fabricated numeric model.
- Mehr Q2: ΔT(B)=2Ph^3/(3EI), ΔT(A)=5Ph^3/(6EI), so frame B has the larger maximum lateral displacement. Preserve A/B labels.
- Mehr Q58: ΔD(P)=5PL^3/(12EI), ΔD(P1)=-P1L^3/(3EI), so P1=5P/4.
- Mehr Q59 asks a threshold; answer key gives x=5L/6.
- Ordibehesht Q1 transfers 8P/9 to the right column; Kright=12EI/h^3 and Δ=2Ph^3/(27EI).
- No missing numerical values or dimensions were guessed.

## Executed validation
- Test: tests/test_t02_batch03_records.py.
- Command: python -m unittest discover -s tests -p 'test_t02_batch03_records.py' -v.
- Environment: Linux container, Python 3.13.5.
- Actual output: Ran 12 tests in 0.001s, OK.
- Checks: 10 unique records; required fields; Esfand Q58 moment envelope, Q59 reaction, Q60 BMD logic; Mehr Q1 slope-deflection, Q2 comparison, Q58 superposition, Q59 zero-deflection, Q60 ratio; Ordibehesht Q1 stiffness split and Q2 virtual-work result.
- These are data-integrity/answer-key arithmetic checks only. They do not execute T02CORE and are not solver regression or comprehensive independent engineering validation.

## Status distinction
- Written locally: 10 records, report and 12-test suite.
- Actually executed: PDF text extraction and visual page review, plus 12/12 data tests.
- Independently checked: listed arithmetic relations only; comprehensive engineering validation remains open.
- GitHub registration/read-back: pending.

## Next step
Continue the next index batch and map exact T02 input models for clear 2D cases. Preserve conceptual BMD questions as a separate postprocessor path where appropriate.
