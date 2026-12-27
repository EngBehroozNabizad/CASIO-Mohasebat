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

- GitHub commits/read-back: JSON `7b0e60947e31f1c7406301a54bf8de9b3c073b59`; tests `6cd635eabc5de7f0ca512583536a86ec8fbc385f`; report `e690941270c34d1da26b36097675b7894dbff71a`; log `6da91f420ceb66c8860731bde6154eb246795053`; workflow `f7097aaa3c4feb94571e8282f3f13486dfdc88fb`; README `74b349054118fb515268ff14c9473fc7440954f9`; PROJECT_STATUS `b70de429f82a74c46bc6089c59ecc4596b6b3a51`. All files were fetched back and key content verified.
- CI for the workflow-trigger commit had not yet appeared at the time of this log update; no CI success is claimed.

- CI Run #49 / ID `52168446533`, Job `161317623272`, commit `f7097aaa3c4feb94571e8282f3f13486dfdc88fb`: success on GitHub Actions ubuntu-latest / CPython 3.13.18. Actual unit output: 159 tests in 0.149s, OK; T02CHECK 3/3, T02ADV 6/6, T02EDGE 7/7, T02BENCH 5/5, T02STRESS 4/4; py_compile success. This is host CI only, not emulator/device execution.
- Master REV195 was read back and verified (1,007,445 characters; 13,384 lines; title, top status, section 221, end marker, preserved REV194 body and GitHub-only policy checked). REV194 was then deleted in commit `5b317511ddc6f97f76628296ad52d50f567642f7`; a subsequent fetch of REV194 returned not found.

- After visual review of original 1399 Mehr Q4 PDF page 4, corrected the left/right base moments in the batch record: left=4PL/3, right=5PL/3 (the earlier extracted record had them swapped). Matrix and extraction report updated. Added normalized frame+axial-spring solver regression; expected left/right magnitudes 4/3 and 5/3.

- Q4 solver regression was executed: host and flat-core parity. CI #70 Run 52178116082 / Job 161348900538: 225 unit tests OK; Q4 host test passed. CI #72 Run 52178284445 / Job 161349434400: 226 unit tests OK; host and flat-core parity tests passed; all T02 probes and py_compile passed.
- Q4 source answer was visually corrected: left base moment 4PL/3; right 5PL/3; option 2 is left value.
- These are host CI runs, not Windows emulator or physical calculator runs.
