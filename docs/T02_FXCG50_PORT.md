# آماده‌سازی T02 برای Casio fx-CG50

تاریخ: 2026-12-27
وضعیت: T02CHECK و T02COMPAT و T02ADV در محیط Python ماشین‌حساب طبق گزارش مستقیم کاربر موفق‌اند؛ T02EDGE در CI میزبان 7/7 PASS شده و اجرای آن روی محیط ماشین‌حساب در انتظار است.

## فایل‌های انتقالی
فایل‌های زیر را در یک پوشه Python ماشین‌حساب قرار دهید:
- T02CORE.py — 30,067 کاراکتر، 732 خط، ASCII-only.
- T02CHECK.py — 2,171 کاراکتر، 75 خط، ASCII-only.
- T02COMPAT.py — 1,680 کاراکتر، 46 خط، ASCII-only؛ 17 probe.
- T02ADV.py — 4,151 کاراکتر، 133 خط، ASCII-only؛ شش آزمون نماینده مسیرهای پیشرفته.

نام فایل‌ها ASCII و حداکثر 8 نویسه پیش از پسوند است. T02CORE هفت نویسه، T02CHECK هشت نویسه، T02COMPAT هشت نویسه و T02ADV شش نویسه دارند. فایل‌های import شونده و درایورهای وابسته باید در یک پوشه باشند.

## تفاوت نسخه ماشین‌حساب با سورس اصلی
- منبع اصلی: src/casio_structural/frame2d.py؛ 31,319 کاراکتر و شامل پیام‌های خطای فارسی.
- نسخه ماشین‌حساب: calculator/fx_cg50/T02CORE.py؛ تمام متن‌های غیر ASCII در پیام‌های خطا با T02 input error جایگزین شده‌اند؛ الگوریتم، روابط و API محاسباتی تغییر داده نشده‌اند.
- وابستگی خارجی وجود ندارد؛ تنها import ماژولی math است و توابع مورد استفاده آن sin, cos, sqrt هستند.
- API اصلی analyze(...) و تابع temperature_initial_deformations(...) حفظ شده‌اند.
- فایل فعلی یک موتور/API است، نه رابط ورود اطلاعات سؤال. src/T02.py نیز صرفاً معرفی قابلیت‌هاست. رابط کاربری ورود اطلاعات مخصوص سؤالات واقعی T02 هنوز ساخته نشده است.

## محدودیت نمایشگر/ویرایشگر FX-CG50
راهنمای رسمی FX-CG50 می‌گوید فایل Python خارجی برای نمایش و ویرایش در Script Editor باید ASCII و حداکثر 300 خط (هر خط حداکثر 255 نویسه) باشد. فایل‌های بزرگ‌تر ممکن است با وجود نمایش در فهرست فایل‌ها، قابل اجرا باشند اما در ویرایشگر باز/نمایش داده نمی‌شوند. T02CORE با 724 خط از حد نمایش/ویرایش عبور می‌کند؛ بنابراین آن را در ماشین‌حساب با OPEN باز نکنید. اجرای موتور از طریق import در فایل‌های آزمون کوچک انجام می‌شود. اجرای T02CHECK و T02COMPAT در محیط Python ماشین‌حساب طبق گزارش کاربر موفق بوده است؛ اجرای T02ADV هنوز در انتظار است.
راهنمای رسمی همچنین می‌گوید فایل‌های قابل import باید در یک پوشه باشند.

منبع رسمی:
https://www.casio.com/content/dam/casio/global/support/manuals/calculators/pdf/004-en/f/fx-CG50_Soft_v330_EN.pdf
- محدودیت ASCII/300 خط: فصل 17، صفحات 17-22 و 17-23.
- import فایل هم‌پوشه: صفحه 17-26.
- نسخه Python ماشین‌حساب: MicroPython 1.9.4 متناسب‌سازی‌شده و محدود به زیرمجموعه‌ای از امکانات Python.

## آزمون‌های میزبان انجام‌شده
GitHub Actions:
https://github.com/EngBehroozNabizad/CASIO-Mohasebat/actions/runs/51688214485

- Run: 51688214485
- Job: 159779939589
- Runner: ubuntu-latest
- Python: CPython 3.13.18
- متغیر محیطی: PYTHONPATH=src:calculator/fx_cg50
- فرمان تست: python -m unittest discover -s tests -v
- خروجی مشاهده‌شده: Ran 145 tests in 0.033s و OK.
- 71 تست اصلی + 74 تست روی نسخه FX-CG50 (شامل 3 تست تحلیلی بسته).
- اجرای T02CHECK.py روی میزبان: 3/3 PASS.
  - طره با نیروی متمرکز انتهایی: خیز -0.00675 m و دوران -0.003375 rad.
  - تیر دوسر ساده با بار گسترده: خیز وسط دهانه -0.002083333333 m و واکنش‌های 2000 N در هر تکیه‌گاه.
  - تیر دو دهانه پیوسته با بار گسترده در هر دو دهانه: واکنش‌های 1500، 5000، 1500 N.
- py_compile برای سورس اصلی، نسخه ماشین‌حساب، تست‌ها و درایور موفق بود.
- نتیجه CI فقط CPython میزبان است؛ سازگاری MicroPython، سرعت و حافظه FX-CG50 را اثبات نمی‌کند.

## وضعیت جاری و گام بعد
- T02CHECK: سه مدل PASS طبق گزارش کاربر در محیط Python ماشین‌حساب.
- T02COMPAT: هفده probe PASS طبق گزارش کاربر در محیط Python ماشین‌حساب.
- T02ADV: شش مورد PASS در CI میزبان؛ اجرای آن روی محیط Python ماشین‌حساب هنوز انجام نشده است.
- گام بعد: انتقال T02ADV.py به پوشه Python کنار T02CORE.py و اجرای آن از File List؛ انتظار RESULT: 6 / 6 و ALL CHECKS PASSED.
- پس از اجرای ماشین‌حساب: آزمون حالات مرزی/ترکیبی، benchmark زمان/حافظه، رابط ورود داده، رگرسیون 56 سؤال فعال و اعتبارسنجی مستقل انجام شود. تا پایان دروازه‌ها T02 برای استفاده آزمونی تأیید نمی‌شود و شروع T09/خرید FX-CG50 متوقف است.


## اصلاح REV182 — خطای enumerate در MicroPython
- کاربر اجرای نسخه قبلی را با خطای `NameError: name 'enumerate' is not defined` گزارش کرد.
- 14 فراخوانی enumerate در T02CORE.py شناسایی و با iterator داخلی `_enumerate(sequence)` جایگزین شد.
- نسخه جدید T02CORE: 30,067 کاراکتر، 732 خط، ASCII-only؛ صفر فراخوانی builtin enumerate باقی مانده است.
- T02CHECK.py بدون تغییر باقی مانده است.
- تست میزبان جدید، اجرای سورس در builtins فاقد enumerate را با مدل طره بررسی می‌کند.
- GitHub Actions Run 51787010463 / Job 160099370001: 146 تست در 0.039 ثانیه، OK؛ T02CHECK روی CPython برابر 3/3 PASS؛ py_compile موفق.
- این نتایج، اجرای MicroPython یا دستگاه FX-CG50 را اثبات نمی‌کنند. کاربر باید T02CORE جدید را جایگزین کند و T02CHECK را دوباره روی ماشین‌حساب اجرا کند.
- مسیر ClassPad طبق تصمیم کاربر متوقف است؛ DEC-0013 تنها مسیر فعال را fx-CG50 تعیین می‌کند.


## اجرای موفق T02CHECK در محیط FX-CG50 — REV183 (2026-12-27)
- کاربر اعلام کرد REV182 در Project Sources جایگزین شده است؛ مبنای پروژه در شروع این مرحله REV182 است.
- کاربر نسخه اصلاح‌شده `T02CORE.py` را در حافظه محیط Python ماشین‌حساب قرار داد و `T02CHECK.py` را اجرا کرد.
- خروجی واقعی گزارش‌شده:
```
T02 FX-CG50 CORE CHECK
CANTILEVER: PASS -0.00675 -0.003375
SIMPLE BEAM: PASS -0.0020833333333333333333 2000.0 2000.0
TWO-SPAN BEAM: PASS 1500.0 5000.0 1500.0000000000001
RESULT: 3 / 3
ALL CHECKS PASSED
```
- نتیجه: هر سه مدل PASS؛ خطای قبلی `NameError: name 'enumerate' is not defined` در این مسیر اجرا تکرار نشد.
- مسیر import ماژول 732 خطی `T02CORE.py` از طریق `T02CHECK.py` موفق گزارش شد. فایل موتور همچنان نباید در Script Editor با OPEN باز شود؛ اجرا از طریق import باقی می‌ماند.
- خروجی‌ها با مقادیر بسته مرجع T02CHECK منطبق‌اند: طره `-0.00675 m` و `-0.003375 rad`؛ تیر دوسر ساده خیز `-0.0020833333333333333 m` و واکنش‌های `2000 N`؛ تیر دو دهانه واکنش‌های `1500, 5000, 1500 N`.
- مقدار آخر `1500.0000000000001` اختلاف ممیز شناور بسیار کوچک با 1500 دارد و در تلرانس تست `1e-5` قرار می‌گیرد.
- نوع شاهد: گزارش مستقیم کاربر از اجرای محیط ماشین‌حساب؛ فایل لاگ مستقل یا مشاهده مستقیم صفحه توسط توسعه‌دهنده وجود ندارد. از متن کاربر به‌تنهایی نمی‌توان مشخص کرد محیط، شبیه‌ساز بوده یا سخت‌افزار فیزیکی؛ بنابراین «اجرای گزارش‌شده در محیط Python ماشین‌حساب FX-CG50» ثبت می‌شود و ادعای اجرای مستقل روی دستگاه فیزیکی مطرح نمی‌شود.
- این آزمون، smoke test سه مدل است؛ اعتبارسنجی جامع مهندسی، پوشش 56 سؤال فعال T02، سرعت/حافظه و آمادگی آزمونی را ثابت نمی‌کند.

## ممیزی ایستای builtinهای دیگر و ابزار آزمون بعدی
- اسکن سورس `T02CORE.py` علاوه بر helper داخلی `_enumerate`، استفاده از `all`, `any`, `map`, `sorted`, `sum`, `zip`, `set`, `max(key=...)`, `isinstance`, `type`, `dict.keys/items/get`, `tuple` و `range` را نشان داد.
- سه مدل فعلی برخی از این مسیرها را اجرا می‌کنند، اما پوشش runtime تک‌تک builtinها و مسیرهای پیشرفته کافی نیست.
- فایل تشخیصی `calculator/fx_cg50/T02COMPAT.py` ساخته شد. 17 آزمون کوچک برای builtinها/رفتارهای فوق اجرا می‌کند؛ فایل ASCII-only و 46 خط است و برای Script Editor زیر حد 300 خط قرار دارد.
- تست میزبان `tests/test_fx_cg50_compat_probe.py` شامل دو آزمون برای ASCII/حد خطوط و اجرای probe است. اجرای محلی با CPython 3.13.5: دو تست PASS؛ خروجی probe روی میزبان `17/17` و `ALL CHECKS PASSED`.
- کاربر اجرای `T02COMPAT.py` را در محیط Python ماشین‌حساب با 17/17 PASS و بدون شکست گزارش کرده است؛ نوع محیط دقیق (شبیه‌ساز/فیزیکی) از گزارش مشخص نیست.
- بسته `T02ADV.py` با شش سناریوی release، translational spring، rigid link، truss، initial deformation و prescribed displacement ساخته شده؛ 133 خط و ASCII-only.
- CI Run 52143652027 / #40 در Ubuntu 26.04.1 و CPython 3.13.18: تعداد 150 تست OK؛ T02ADV برابر 6/6 PASS؛ T02CHECK موفق؛ py_compile موفق.
- اجرای T02ADV روی محیط Python ماشین‌حساب هنوز انجام نشده است.
- گام بعد: انتقال `T02ADV.py` به همان پوشه Python و اجرای آن از File List؛ `T02CORE.py` و `T02CHECK.py` بدون تغییر بمانند. خروجی مورد انتظار `RESULT: 6 / 6` و `ALL CHECKS PASSED` است.
- پس از نتیجه ماشین‌حساب، حالات مرزی/ترکیبی و benchmark زمان/حافظه با APIهای واقعاً موجود طراحی می‌شوند؛ هیچ API زمان/حافظه بدون آزمون فرض نمی‌شود.


## بسته T02EDGE — REV187 (2026-12-27)
فایل `calculator/fx_cg50/T02EDGE.py` را در همان پوشه Python کنار `T02CORE.py` قرار دهید. فایل 7 سناریوی مرزی/ترکیبی را اجرا می‌کند و زیر 300 خط و ASCII-only است.

سناریوها: (1) کرنش اولیه خرپا + جابه‌جایی محوری تحمیلی، (2) دو خرپای موازی با کرنش‌های آزاد متفاوت، (3) انبساط حرارتی آزاد خرپا، (4) خرپای کاملاً مقید تحت دما، (5) قاب دو دهانه با release و بار گسترده یکنواخت/خطی و بار گره‌ای همراه کنترل تعادل، (6) وارونگی جهت عضو خرپایی مورب، (7) رد طول صفر و E/A/I غیرمثبت.

CI میزبان: [Run #44](https://github.com/EngBehroozNabizad/CASIO-Mohasebat/actions/runs/52148787063)؛ 152 تست OK، T02CHECK=3/3، T02ADV=6/6، T02EDGE=7/7 و py_compile موفق. Run #43 به دلیل اشتباه تایپی در harness شکست خورد؛ تابع اصلاح و Run #44 موفق شد.

**گام اجرای محیط هدف:** فقط `T02EDGE.py` را از File List ماشین‌حساب اجرا کنید؛ `T02CORE.py` و فایل‌های قبلی را تغییر ندهید. خروجی مورد انتظار `RESULT: 7 / 7` و `ALL CHECKS PASSED` است. این خروجی هنوز روی محیط ماشین‌حساب مشاهده نشده است.

## آرشیو و نمایه 56 سؤال — REV187
- دو RAR ارسالی به 13 PDF استخراج شدند؛ SHA-256 و page count در `docs/question-archive/T02_QUESTION_BANK_56_EXTRACTION.md` ثبت شده است.
- نمایه `T02_QUESTION_BANK_56_INDEX.csv` شامل 56 ردیف F01/T02 بر اساس ماتریس‌های Master است. سؤال 28 آبان 1405 با خانواده F02 و الگوریتم T02 cross-family است و در شمار 56 ردیف F01/T02 نیست، ولی برای شاخه حرارتی موتور مرتبط است.
- نمایه‌سازی اولیه انجام شده؛ استخراج و بازبینی کامل متن، شکل، ابعاد، واحدها و پاسخ مرجع هر سؤال هنوز باقی است.


# T02 emulator runner — preparation report

Date: 2026-12-30
Repository: `EngBehroozNabizad/CASIO-Mohasebat`, branch `main`

## Purpose and scope
- Added `calculator/fx_cg50/T02RUN.py` as a calculator-side entry point.
- It imports and runs the existing small calculator probes in sequence: `T02CHECK.py`, `T02COMPAT.py`, and `T02ADV.py`.
- The three modules retain their own per-check output and final RESULT lines. The runner reports import/runtime exceptions separately and asks the operator to inspect each module's result.
- Expected probe totals are 3 + 17 + 6 = 26 checks. This runner does NOT yet execute the 54 historical question models; those are currently expressed as desktop `unittest` methods and need a separate MicroPython-compatible question harness after the initial emulator gate.

## FX-CG50 constraints
- Keep `T02RUN.py`, `T02CORE.py`, `T02CHECK.py`, `T02COMPAT.py`, and `T02ADV.py` in the same Python folder.
- Run `T02RUN` from the calculator Python file list.
- Do not OPEN `T02CORE.py` in Script Editor: the existing port guide records that it exceeds the 300-line editor display limit. The runner imports it indirectly through the probe modules.
- Runner is ASCII-only and below 300 lines; it avoids `unittest`, `importlib`, `pathlib`, and `subprocess`.
- A module that imports successfully can still report individual FAIL/ERROR results; inspect all three RESULT lines and the final module completion messages.

## Files
- `calculator/fx_cg50/T02RUN.py`
- `tests/test_t02_emulator_runner.py`
- Updated `.github/workflows/t02-ten-question-regression.yml` to test and compile the runner.

## Validation status
- Written and registered: yes; see commits `f4d06ff2ab685544013261e268c64869809ddd17`, `76e023a7bd89b088179c97c05f19d91f64ac7432`, and `2fb75d5b14760862f2dafeb26a25c6bf43ed4a82`.
- GitHub read-back and host CI: pending at the time this report was drafted.
- Windows FX-CG50 emulator: not yet executed in this session.
- Physical FX-CG50: not purchased / not tested.
- No claim of 54-question emulator coverage or exam readiness is made.

## Operator procedure
1. Copy the five `.py` files listed above into one Python folder in the emulator.
2. Open the Python file list and run `T02RUN`.
3. Capture or transcribe the complete output, especially the three `RESULT` lines and any `RUN ERROR`.
4. A successful initial gate should show `3 / 3`, `17 / 17`, and `6 / 6`, with no import/runtime error.
5. Report the exact output. Do not treat the expected values above as observed results.

## Next engineering step
After the initial emulator gate, build a separate compact, menu-driven manual input interface for the general T02 frame solver. It must accept user-defined nodes, members, restraints, loads, releases and requested output quantities; it must not hard-code the 54 answer cases. The 54 historical cases will then be converted into representative manual-entry verification scenarios and used to validate the input workflow and solver behavior.
