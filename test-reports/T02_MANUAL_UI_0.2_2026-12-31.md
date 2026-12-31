# T02 manual input UI — expanded solver API coverage 0.2

Date: 2026-12-31
Repository: `EngBehroozNabizad/CASIO-Mohasebat` / `main`
Source commit under test: `856557a0d813e478301f89f3adb7db54a999bc28`

## Implementation
`calculator/fx_cg50/T02UI.py` now exposes the supported `T02CORE.analyze` inputs:
- 2D nodes and frame members with E/A/I and axial-deformation toggle.
- Independent axial truss members (E/A).
- Frame end rotational releases.
- UX/UY/RZ restraints and nodal Fx/Fy/Mz.
- Uniform, linearly varying and point local frame-member loads (including local couple).
- Grounded translational springs at a user-entered direction angle and rotational springs.
- Exact rigid links using master/slave node IDs.
- Frame/truss initial axial strain; frame initial curvature.
- Temperature input converted to the core's documented strain/curvature fields.
- Prescribed displacement/rotation at a restrained DOF.
- Output views for displacements, reactions, frame/truss end forces, spring forces and ratio of two selected scalar results.

No historical answer or question model is embedded in the program.

## Tests actually executed
GitHub Actions:
- T02 Ten-Question Regression run #88, run ID `53001613527`, commit `856557a0d813e478301f89f3adb7db54a999bc28`: SUCCESS.
- Full host suite: `python -m unittest discover -s tests -v`; 286 tests, OK (0.179 s).
- `python -m py_compile calculator/fx_cg50/T02CORE.py tests/test_t02_question_models.py tests/test_t02_batch06.py tests/test_t02_batch07.py tests/test_t02_batch08.py tests/test_t02_batch09.py tests/test_t02_batch10.py calculator/fx_cg50/T02RUN.py calculator/fx_cg50/T02UI.py tests/test_t02_manual_ui.py`: completed successfully.
- T02 Host Regression run #88, run ID `53001613448`: SUCCESS; existing T02 smoke, advanced, boundary, benchmark and stress probes completed successfully.
- Three manual UI tests passed: cantilever manual entry, invalid DOF parser recovery, and forwarding of truss/spring/rigid-link/initial-deformation/prescribed-displacement inputs to the solver API.

## What is and is not validated
- Written/registered: expanded UI, three UI tests and updated guide are committed to GitHub.
- Actually executed: the above host CI runs and 286-test suite; py_compile succeeded.
- Independently validated: the cantilever UI test checks the known core displacement/rotation values; the extended-input test uses a mocked solver to verify API argument forwarding, not physical correctness of every advanced feature.
- Not yet executed: T02UI on Windows FX-CG50 emulator or physical FX-CG50.
- Not yet established: manual re-entry and answer-key comparison for each of the 54 2D historical questions through T02UI. Existing 54/55 question-oriented core coverage is not equivalent to UI end-to-end coverage.
- The one conceptual 2D item does not produce a numeric solver result. The Grillage 3D question is outside the 2D solver scope.

## Known limits
- Temporary UI caps remain 12 nodes, 20 frame members, 20 truss members, 30 member loads, 12 springs and 12 rigid links. They are not hardware benchmark-derived maximums.
- The core does not accept independent distributed/point member loads on truss elements; truss loading is nodal.
- No model save/restore.
- Ratio mode computes a raw scalar ratio only; it does not apply code-prescribed load combinations.
- Unit conversion is manual and user-managed.

## Next actions
1. Run T02UI in Windows FX-CG50 emulator with the documented cantilever input and capture the full output.
2. Create a 54-row UI reconstruction checklist tied to the existing question models and feature requirements; exercise each applicable model through manual-entry UI or a deterministic input harness.
3. Benchmark the UI/core model sizes on the emulator; do not treat host timing as FX-CG50 memory/speed evidence.
4. After the 54-model UI regression and emulator run, assess remaining gaps and only then describe the UI as covering all 54 historical questions.


## Display compatibility update — 2026-12-31

- `T02UI.py` now routes all visible messages through a shared display wrapper with a hard maximum of 21 characters per rendered line.
- Input prompts are printed through the same wrapper; the actual input cursor uses the short prompt `> ` so long prompt strings do not get clipped by the calculator input field.
- Existing `if __name__ == "__main__": run() entry point is retained. Launch the file itself from Python File List with RUN; do not start it by importing it from the Python Shell. The previous user interaction used Shell imports, so it did not demonstrate direct file launch.
- Added a host regression test asserting that every line emitted by the display helper is at most 21 characters.
- The 21-character width is a conservative implementation target based on the user's emulator screenshot; exact glyph capacity and behavior still require visual confirmation on the user's emulator.
- This commit records implementation only. No local host test, py_compile, GitHub Actions run, or new emulator execution has yet been observed for this display update.


## Host CI after display update
- T02 Ten-Question Regression run #90, run ID 53008212629: SUCCESS.
- Full host suite: 287 tests, OK (0.198 s).
- The new test_display_output_is_wrapped_to_21_columns passed.
- py_compile step included calculator/fx_cg50/T02CORE.py, T02UI.py, T02RUN.py, tests/test_t02_manual_ui.py and the T02 historical regression suites; step completed successfully.
- T02 Host Regression run #89, ID 53008196164: SUCCESS; 286 tests OK and its existing smoke/compile steps passed. Run #90 is the run that includes the new display-width test.
- Environment: GitHub-hosted CPython; this does not validate MicroPython runtime or actual emulator screen fit.
- Still pending: direct RUN launch and visual inspection by user in Windows FX-CG50 emulator; physical calculator not tested.


## اصلاح مسیر اجرای RUN در FX-CG50 — 2026-12-31

- مشاهده واقعی کاربر: پس از انتخاب RUN، محیط Shell عبارت `from T02UI import *` را نشان داد؛ بنابراین فایل به‌صورت ماژول import می‌شود و `__name__` برابر `__main__` نیست.
- علت: guard قبلی `if __name__ == "__main__": run()` در مسیر import اجرا نمی‌شود.
- اصلاح سورس: تابع `_should_autorun` در حالت اجرای اسکریپت یا زمانی که `sys.implementation.name == "micropython"` باشد، `run()` را فعال می‌کند. در CPython، import عادی همچنان بدون شروع تعاملی باقی می‌ماند.
- تست میزبان جدید سیاست اجرای اسکریپت، import در MicroPython و import در CPython را جدا کنترل می‌کند.
- وضعیت در لحظه ثبت: سورس و تست نوشته شده‌اند؛ اجرای میزبان/CI و اجرای مجدد در emulator هنوز pending است.
- اجرای مستقیم MicroPython در emulator هنوز باید توسط کاربر تأیید شود؛ CI میزبان به‌تنهایی رفتار کلید RUN را اثبات نمی‌کند.

## Host CI after auto-launch correction — 2026-12-31

- Commit: `639cd97d057a3cbd66ec754f0fd78ca1f9cfd8a9`.
- T02 Ten-Question Regression #91, run ID `53011335386`: SUCCESS; 288 tests OK in 0.155 s; all four T02UI tests passed, including the auto-launch policy test; py_compile step completed successfully.
- T02 Host Regression #90, run ID `53011335368`: SUCCESS; 288 tests OK in 0.192 s; T02CHECK 3/3, T02ADV 6/6, T02EDGE 7/7, T02BENCH 5/5, T02STRESS 4/4; py_compile successful.
- Both workflows used GitHub-hosted CPython 3.13.18. They validate host behavior and the runtime-selection helper, not actual MicroPython import behavior or the emulator's RUN key.
- Pending user validation: select T02UI.py in Python File List and press RUN; the first visible prompt must request the number of nodes without manually typing import/run.


## Correction: tolerate FX-CG50 builds without `sys` — 2026-12-31

- User reported a runtime error at line 4 because `sys` was not recognized. This is direct evidence that the previous source's unconditional `import sys` is incompatible with the tested calculator Python environment.
- Removed the unconditional top-level `import sys`. Runtime detection now attempts a guarded local import; if `sys` or implementation metadata is unavailable, it falls back to the calculator runtime label `micropython`. CPython continues to report `cpython` and does not auto-run on ordinary test import.
- Added host tests for both the missing-`sys` fallback and CPython identification.
- Expected behavior: RUN imports T02UI in the calculator, fallback identifies the target runtime, and `run()` starts without manually typing a command.
- Actual calculator/emulator behavior remains pending user execution. Host tests and CI cannot prove that the target's import semantics match this fallback.


## CI evidence for guarded sys fallback — 2026-12-31

- Commit: `26245c64d9d85118e5832d29b19e7ef585b7231f`.
- T02 Ten-Question Regression #92 / run ID `53012918536`: SUCCESS; 290 tests in 0.273 s; `py_compile` completed successfully for T02UI and its tests.
- T02 Host Regression #91 / run ID `53012918583`: SUCCESS; 290 tests in 0.135 s; smoke 3/3, advanced 6/6, edge 7/7, benchmark 5/5, stress 4/4; `py_compile` successful.
- New UI tests verify that runtime detection falls back to `micropython` when importing `sys` raises ImportError, and that CPython remains identifiable as `cpython`.
- Both workflows run on GitHub-hosted CPython. They do not establish actual FX-CG50 emulator RUN behavior.
- Pending user acceptance: replace T02UI.py and press RUN from Python File List; the program should immediately request node count without manually entering a command.
