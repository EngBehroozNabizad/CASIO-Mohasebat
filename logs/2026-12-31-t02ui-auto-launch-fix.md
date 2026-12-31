# گزارش اصلاح اجرای خودکار T02UI در FX-CG50 — 2026-12-31

## مشاهده کاربر
- انتخاب RUN در Python File List به Shell با دستور `from T02UI import *` منتهی شد.
- در این مسیر ماژول import می‌شود؛ guard مبتنی بر `__name__ == "__main__"` اجرا نمی‌شود.
- فراخوانی دستی `run()` از Shell برنامه را شروع کرد، اما این رفتار معیار پذیرش نیست.

## تغییر پیاده‌سازی
- T02UI اکنون نام runtime را از `sys.implementation.name` می‌خواند.
- اگر فایل script باشد یا runtime برابر MicroPython باشد، تابع `run()` خودکار اجرا می‌شود.
- import عادی در CPython برای تست‌ها اجرای تعاملی را شروع نمی‌کند.
- تست میزبان سیاست سه حالت script / MicroPython import / CPython import را کنترل می‌کند.

## وضعیت شواهد در زمان ثبت
1. نوشته‌شده: تغییر T02UI، تست، راهنمای کاربر، گزارش و وضعیت پروژه.
2. اجراشده: هنوز هیچ تست یا py_compile جدیدی برای این commit مشاهده نشده است.
3. مستقلاً اعتبارسنجی‌شده: هنوز انجام نشده؛ اجرای واقعی RUN در emulator پس از CI لازم است.

## نقطه توقف
- ابتدا GitHub Actions شامل full host suite و py_compile را بررسی کن.
- سپس کاربر فایل T02UI.py را از Python File List با RUN اجرا کند؛ نباید دستور دستی وارد شود.
- معیار موفقیت: اولین prompt برنامه، درخواست تعداد گره‌ها باشد.
- اگر فقط Shell prompt ظاهر شد، خروجی دقیق و مقدار runtime باید دوباره بررسی شود.

## نتیجه CI میزبان پس از commit
- Commit: `639cd97d057a3cbd66ec754f0fd78ca1f9cfd8a9`.
- T02 Ten-Question Regression #91 / ID `53011335386`: 288 tests OK در 0.155s؛ py_compile موفق.
- T02 Host Regression #90 / ID `53011335368`: 288 tests OK در 0.192s؛ smoke=3/3، advanced=6/6، edge=7/7، benchmark=5/5، stress=4/4؛ py_compile موفق.
- محیط: GitHub-hosted CPython 3.13.18. این CI اجرای MicroPython در emulator را ثابت نمی‌کند.
- گام بعد: اجرای RUN توسط کاربر و مشاهده prompt تعداد گره‌ها، بدون دستور دستی.

## بازنشست Master قبلی
- REV223 read-back شد؛ سپس REV222 با commit `4f68982d66240578f23ea8a10c42a2b7b168736a` حذف شد.
- fetch مجدد REV222 پاسخ NOT_FOUND داد و فهرست docs فقط `MASTER_REFERENCE_CASIO_REV223.md` را نشان داد.
- REV223 پس از افزودن این تأییدیه دوباره read-back می‌شود.


## Follow-up correction after user runtime error — 2026-12-31
- User reported that the FX-CG50 Python environment did not recognize `sys` at line 4. The previous unconditional `import sys` was therefore not compatible with the target runtime; previous CPython CI success did not expose this.
- Removed top-level `import sys`. Added `_runtime_name()` with guarded local import and fallback to `micropython` when `sys` or implementation metadata is unavailable. CPython remains identified as `cpython`.
- Added two host tests: unavailable-sys fallback and CPython runtime identification.
- Pending: run full host suite/py_compile in GitHub Actions, then ask user to replace T02UI.py and execute RUN. No target-side success is claimed yet.

## CI evidence for REV224 correction
- Commit: `26245c64d9d85118e5832d29b19e7ef585b7231f`.
- T02 Ten-Question Regression #92 / ID `53012918536`: SUCCESS; 290 tests in 0.273s; py_compile successful including T02UI and UI tests.
- T02 Host Regression #91 / ID `53012918583`: SUCCESS; 290 tests in 0.135s; smoke=3/3, advanced=6/6, edge=7/7, benchmark=5/5, stress=4/4; py_compile successful.
- New tests cover ImportError fallback when sys is unavailable and CPython identification.
- These workflows used GitHub-hosted CPython; actual calculator RUN behavior remains pending user verification.

## بازنشست REV223 و کنترل Master یکتا
- REV224 پس از read-back موفق، با commit حذف `770df63479555b521bf0152d160c73ba92f4e748` جایگزین REV223 شد.
- fetch مجدد REV223 پاسخ NOT_FOUND داد؛ فهرست docs فقط `MASTER_REFERENCE_CASIO_REV224.md` را نشان داد.
- REV224 با افزودن این تأییدیه دوباره read-back می‌شود.
