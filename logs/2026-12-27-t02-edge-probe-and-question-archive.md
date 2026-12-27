# نشست 2026-12-27 — بسته T02EDGE و بازیابی آرشیو سؤال‌ها

## مخزن و مقصد
- مقصد: `EngBehroozNabizad/CASIO-Mohasebat`; مالک `EngBehroozNabizad`; شاخه `main`; پیش از نوشتن metadata و push=true بررسی شد.
- HEAD قبل از تغییرات T02EDGE: `ecdc598a2b26668533d914d1e550a62ef3f083fb`.
- commit اولیه: `c99bf1d03b3579ec45ad18c40fd50fc475051f72`.
- CI #43 به علت نام اشتباه تابع در probe driver شکست خورد؛ اصلاح شد و قبولی برای اجرای شکست‌خورده ادعا نمی‌شود.
- commit اصلاحی: `ad94a0d3446898e89e56d5aed9a4ebee2536b675`.
- CI #44: Run ID `52148787063`; Job ID `161254610219`; conclusion=success.

## تغییرات کد و آزمون
- `calculator/fx_cg50/T02EDGE.py`: 7 آزمون مرزی/ترکیبی.
- `tests/test_fx_cg50_edge_probe.py`: ASCII/حد خطوط و اجرای probe.
- `.github/workflows/t02-host-tests.yml`: اجرای T02EDGE و py_compile.
- Blob نهایی T02EDGE: `36c2c86c5d227255039f38ab9b5ba30f8a21d9a1`.
- Blob harness: `89394ff820e40a56c5bd9974dfc6e45564473e27`.
- Blob workflow: `e23ac2eff860ef2170b12f4c61e63705afe68ec1`.

## نتیجه CI
- `python -m unittest discover -s tests -v`: 152 تست در 0.053 ثانیه؛ OK.
- T02CHECK=3/3، T02ADV=6/6، T02EDGE=7/7؛ py_compile موفق.
- این نتیجه CPython میزبان است، نه اجرای MicroPython روی ماشین‌حساب.

## بازیابی آرشیو
- دو RAR ارسالی با libarchive 3.7.4 استخراج شدند؛ 13/13 PDF بازیابی شد.
- محیط: Python 3.13.5، Poppler 25.06.0.
- SHA-256 آرشیوها و PDFها در `docs/question-archive/T02_QUESTION_BANK_56_EXTRACTION.md` ثبت شد.
- نمایه 56 ردیف F01/T02 در `docs/question-archive/T02_QUESTION_BANK_56_INDEX.csv` ساخته شد.
- سؤال 28 آبان 1405 با خانواده F02 و الگوریتم T02 cross-family است و در شمار 56 سؤال F01/T02 قرار نمی‌گیرد؛ برای شاخه حرارتی موتور مرتبط است.
- متن/شکل/داده/جواب مرجع هر 56 سؤال هنوز باید موردبه‌مورد استخراج و تأیید شود.

## نقطه توقف
1. کاربر `T02EDGE.py` را کنار `T02CORE.py` در همان پوشه Python ماشین‌حساب قرار دهد و فقط T02EDGE را از File List اجرا کند.
2. پس از نتیجه واقعی محیط هدف، benchmark زمان/حافظه و حد عملی مدل آغاز شود.
3. آماده‌سازی بانک 56 سؤال به batchهای 10 تا 12 تایی ادامه یابد؛ شکل‌ها و داده‌ها از PDF اصلی کنترل شوند.
