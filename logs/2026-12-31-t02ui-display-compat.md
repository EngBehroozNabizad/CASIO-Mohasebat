# T02UI display compatibility update — 2026-12-31

Repository: EngBehroozNabizad/CASIO-Mohasebat
Branch: main

## User-observed issue
The user launched T02UI through Python Shell imports and reported that long prompts were clipped at the right edge; the calculator waited for input, preventing horizontal navigation of the prompt.

## Changes written
- `calculator/fx_cg50/T02UI.py`: added a shared output wrapper with 21-character maximum line width; all prompts now display through the wrapper and input uses a short `> ` cursor prompt.
- Existing `if __name__ == "__main__": run() entry point retained. Intended launch is selecting T02UI.py in Python File List and pressing RUN.
- `tests/test_t02_manual_ui.py`: added a 21-character line-width regression test.
- `docs/T02_MANUAL_INPUT_GUIDE.md`: documented direct launch and display behavior.
- Updated the manual UI report, README and PROJECT_STATUS.

## Validation status
- Written/registered: changes committed to GitHub in this session.
- Actually executed: no host tests, py_compile, GitHub Actions, or new emulator run observed yet.
- Independently validated: no.
- The 21-character limit is conservative and based on the screenshot; final visible fit must be confirmed by direct emulator launch.

## Next step
Run host tests and py_compile, then ask the user to launch T02UI.py from Python File List with RUN and report the first prompt.
