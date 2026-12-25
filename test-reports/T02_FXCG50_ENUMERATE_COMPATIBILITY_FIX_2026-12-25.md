# گزارش رفع ناسازگاری enumerate در T02 برای FX-CG50 — 2026-12-25

## گزارش خطای مشاهده‌شده
کاربر نسخه قبلی `T02CORE.py` و `T02CHECK.py` را در حافظه ماشین‌حساب وارد و `T02CHECK.py` را اجرا کرد. خطای گزارش‌شده:
```
file "T02CHECK.py", line 22, in <module>
file "T02CORE.py", line 452, in analyze
NameError: name 'enumerate' is not defined
```
این خطا نشان داد نسخه محدود Python دستگاه، برخلاف CPython میزبان، تابع builtin `enumerate` را در دسترس ندارد.

## اصلاح سورس واقعی
- فایل اصلاح‌شده: `calculator/fx_cg50/T02CORE.py`.
- تعداد استفاده‌های `enumerate(...)` در نسخه قبلی: 14.
- همه 14 استفاده با iterator داخلی `_enumerate(sequence)` جایگزین شدند.
- پیاده‌سازی داخلی از پیمایش ترتیبی و شمارنده استفاده می‌کند و به builtin `enumerate` وابسته نیست.
- هیچ رابطه، الگوریتم سازه‌ای، API ورودی یا ساختار خروجی عمداً تغییر نکرده است.
- نسخه جدید 30,067 کاراکتر و 732 خط است و ASCII-only باقی مانده است.
- `T02CHECK.py` از نظر محتوا تغییر نکرده؛ باید با نسخه جدید T02CORE در همان پوشه بماند.

## تست رگرسیون جدید
در `tests/test_fx_cg50_core.py` تست `test_core_runs_without_builtin_enumerate` افزوده شد. تست:
1. سورس واقعی T02CORE را در namespace تازه اجرا می‌کند.
2. از کپی builtins میزبان، `enumerate` را حذف می‌کند.
3. حل طره نمونه را اجرا می‌کند.
4. خیز و دوران را با جواب بسته مقایسه می‌کند.
نتیجه تست در CI: PASS.

## اجرای واقعی GitHub Actions
- Workflow: T02 Host Regression.
- Run ID: 51787010463؛ Run number: 36.
- Job ID: 160099370001.
- Commit: `e7819c1e84fe10f299f38b2af1dd51d0e40ae395`.
- Runner: Ubuntu 26.04.
- Python: CPython 3.13.18.
- فرمان تست: `python -m unittest discover -s tests -v`.
- خروجی مشاهده‌شده: `Ran 146 tests in 0.039s` و `OK`.
- تست جدید حذف builtin enumerate نیز PASS شد.
- فرمان smoke: `python calculator/fx_cg50/T02CHECK.py`.
- خروجی واقعی:
```
T02 FX-CG50 CORE CHECK
CANTILEVER: PASS -0.006750000000000001 -0.0033750000000000004
SIMPLE BEAM: PASS -0.0020833333333333333 2000.0000000000002 1999.9999999999998
TWO-SPAN BEAM: PASS 1499.9999999999998 5000.0 1500.0000000000005
RESULT: 3 / 3
ALL CHECKS PASSED
```
- فرمان compile:
`python -m py_compile src/T02.py src/casio_structural/__init__.py src/casio_structural/frame2d.py tests/test_frame2d.py calculator/fx_cg50/T02CORE.py calculator/fx_cg50/T02CHECK.py tests/test_fx_cg50_core.py`
- مرحله compile موفق بود.
- Run URL: https://github.com/EngBehroozNabizad/CASIO-Mohasebat/actions/runs/51787010463

## تفکیک وضعیت
| مورد | وضعیت |
|---|---|
| سورس اصلاح‌شده | نوشته شد |
| ثبت GitHub و read-back | انجام شد |
| حذف همه 14 فراخوانی builtin enumerate | تأیید ایستا؛ صفر مورد باقی است |
| ASCII-only بودن T02CORE | تأیید ایستا |
| تست میزبان بدون builtin enumerate | PASS |
| رگرسیون میزبان | 146/146 PASS |
| سه مدل بسته T02CHECK روی CPython | 3/3 PASS |
| py_compile | موفق |
| اجرای MicroPython 1.9.4 واقعی | انجام نشده |
| اجرای روی شبیه‌ساز/سخت‌افزار FX-CG50 پس از اصلاح | منتظر اجرای مجدد کاربر |
| اعتبارسنجی مستقل جامع مهندسی | انجام نشده |

## اقدام لازم کاربر
1. نسخه قبلی `T02CORE.py` را در پوشه Python ماشین‌حساب با نسخه جدید جایگزین کند.
2. `T02CHECK.py` فعلی را نگه دارد؛ تغییر لازم ندارد.
3. هر دو فایل در همان پوشه باشند.
4. از فهرست Python فقط `T02CHECK.py` را اجرا کند؛ T02CORE با OPEN باز نشود.
5. خروجی کامل یا خطای جدید را عیناً گزارش کند. انتظار میزبان 3/3 PASS است، اما تا مشاهده روی ماشین‌حساب قبولی دستگاه ثبت نمی‌شود.

## تصمیم بستر
کاربر ClassPad 330 را به‌دلیل نداشتن Python و ریسک محدودیت زبان برای آزمون کنار گذاشت. از این تاریخ مسیر اصلی فقط fx-CG50 است؛ توسعه/نصب/اجرای ClassPad متوقف و مستندات آن صرفاً سابقه نگهداری می‌شوند. تصمیم خرید FX-CG50 همچنان به موفقیت آزمون واقعی و ارزیابی‌های لازم وابسته است.
