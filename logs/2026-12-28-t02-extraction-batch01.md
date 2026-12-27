# Session log — T02 extraction batch 01 — 2026-12-28

- Reconfirmed repository identity and write permission for `EngBehroozNabizad/CASIO-Mohasebat`, owner `EngBehroozNabizad`, branch `main`; no RASTA write was made.
- Read complete Master REV194 from GitHub (1,001,779 characters; 13,319 lines), README, PROJECT_STATUS, recent commits, and relevant REV191/REV192 question-bank and stress reports.
- Extracted both user-uploaded RAR archives with libarchive 3.7.4. Their SHA-256 hashes match the previous manifest; all 13 extracted PDF hashes also match.
- Visually reviewed the first 10 matrix-linked rows, including 1398 Mehr PDF page 37 to verify the printed question number.
- Created 10 structured records: nine remain T02 candidates pending exact model mapping; 1398 Mehr Q36 is a source/matrix classification mismatch and is excluded from T02 implementation pending correction.
- Open issues: Q17 upward/downward shear mapping; Q11 answer-key-only service factor and drift limit; exact rigid constraints/topology for several frame models.
- Added six data-integrity/arithmetic tests. Command: `python -m unittest discover -s tests -p 'test_t02_batch01_records.py' -v`; actual result: 6 tests passed, `OK`.
- No T02CORE solver regression or Windows emulator run was performed in this batch.
- Next: continue the next batch and start exact input mapping for candidates whose geometry and supports are unambiguous.
