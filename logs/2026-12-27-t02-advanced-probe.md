# گزارش نشست — طراحی و CI بسته T02ADV — 2026-12-27

## مرجع و مقصد
- Project Sources در آغاز این گام REV183 تأییدشده بود؛ در همین نشست REV184 برای ثبت نتیجه T02COMPAT ایجاد شد.
- مخزن دقیق: `EngBehroozNabizad/CASIO-Mohasebat`؛ مالک `EngBehroozNabizad`؛ شناسه 1497102981؛ branch `main`؛ push=true.
- ClassPad 330 طبق تصمیم کاربر متوقف است؛ هیچ توسعه جدیدی برای آن انجام نشد.
- هیچ تغییری در RASTA انجام نشد.

## نتیجه جدید پیش از بسته پیشرفته
- کاربر اجرای T02COMPAT را با 17/17 PASS و بدون شکست گزارش کرد.
- این نتیجه در گزارش `test-reports/T02_FXCG50_COMPAT_DEVICE_RESULT_2026-12-27.md` و Master REV184 ثبت شد.

## بسته T02ADV
- `calculator/fx_cg50/T02ADV.py`: 133 خط، 4,151 کاراکتر، ASCII-only؛ شش آزمون نماینده برای release، فنر انتقالی، rigid link، truss، initial deformation و prescribed displacement.
- `tests/test_fx_cg50_advanced_probe.py`: دو آزمون harness برای ASCII/حد خطوط و اجرای خروجی probe در میزبان.
- `.github/workflows/t02-host-tests.yml`: اجرای T02ADV و py_compile آن به workflow افزوده شد.
- فایل‌ها از GitHub بازخوانی شدند؛ Blob SHAها:
  - T02ADV.py: `e3182957b26ebaf6dea21807995ab29658f49456`
  - harness: `22f8d2a297f5ff041cbf0a33178555594b303ed0`
  - workflow: `5a8524e851b7c0f5c2236822077b40b2cd691dd2`

## اجرای واقعی CI میزبان
- Run #40 / ID `52143652027`; Job `161238160748`.
- Commit: `29eee468b9dbb88f74e364c8c0a3f01cb9ca8e78`.
- Ubuntu 26.04.1؛ CPython 3.13.18.
- فرمان: `python -m unittest discover -s tests -v`.
- خروجی: 150 تست در 0.082 ثانیه؛ OK.
- T02ADV: هر شش مورد PASS؛ `RESULT: 6 / 6`؛ `ALL CHECKS PASSED`.
- T02CHECK نیز در همان workflow موفق شد.
- `py_compile) سورس و تست‌ها موفق؛ Workflow conclusion=success.
- لینک: https://github.com/EngBehroozNabizad/CASIO-Mohasebat/actions/runs/52143652027

## مرز نتیجه
- این‌ها اجراهای میزبان CPython هستند؛ اجرای T02ADV روی محیط Python ماشین‌حساب هنوز انجام نشده است.
- شش سناریو فقط نماینده مسیرها هستند؛ همه ترکیب‌ها/حالات مرزی و اعتبارسنجی مستقل مهندسی پوشش داده نشده‌اند.

## نقطه توقف بعدی
کاربر فقط T02ADV.py را کنار T02CORE.py در پوشه Python ماشین‌حساب قرار دهد و از File List اجرا کند. انتظار 6/6 PASS است. T02CORE و T02CHECK نباید تغییر کنند. پس از گزارش خروجی واقعی، مسیرهای fail/edge و benchmark زمان/حافظه طراحی می‌شود. رگرسیون 56 سؤال فعال، رابط ورودی، اعتبارسنجی مستقل و ارزیابی سخت‌افزار همچنان بازند؛ T09 و خرید FX-CG50 تأیید نشده‌اند.
