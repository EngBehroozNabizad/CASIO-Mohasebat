# T02 56-question matrix linkage — 2026-12-27

## Work completed
The 56-row index `docs/question-archive/T02_QUESTION_BANK_56_INDEX.csv` was enriched with a new `matrix_row_verbatim` field. Each row now carries the exact corresponding source row from its existing exam question matrix, preserving the matrix's classification, summary, answer-key hint (where present), audit note, and status wording.

## Reconciliation
- Input index: 56 active F01/T02 rows.
- Source matrices: 13 exam matrices from 1398 Mehr through 1405 Aban.
- Matched rows: 56/56.
- Unmatched index rows: 0.
- The 1404 Dey matrix uses a different column structure; its six T02 rows were linked using the question number in the first column and the exact matrix row text.
- The 1405 Aban Q28 T02 entry belongs to F02, not F01; it remains cross-family and is not added to the 56-row F01/T02 index.

## What this does and does not establish
- Established: each of the 56 index entries is linked to its exact T02/F01 row in the relevant question matrix.
- Preserved: matrix answer/key hints and audit notes verbatim; no source wording was rewritten.
- Not established: complete transcription of every original question stem, all dimensions and load values from figures, full unit normalization, or independently checked numerical answer for each item.
- No missing numerical values or figure dimensions were guessed.

## GitHub
- File: `docs/question-archive/T02_QUESTION_BANK_56_INDEX.csv`
- New blob SHA after read-back: `f90870c1bbb197d09cdfbe773b3b71833d4d5259`
- Commit: `7952fda6f3c40be480b570a5fdb363c1ab6a9288`
- Read-back: 56 data rows, 10 columns, exact new header verified.

## Next
Extract exact input data and answer references from the original PDFs for each question, using the matrix-linked question/page references. Prioritize a compact first batch of T02 subtypes that the current solver can already represent, while keeping ambiguous figures and missing data explicitly open.
