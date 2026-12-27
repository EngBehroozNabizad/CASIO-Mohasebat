# وضعیت جاری پروژه Casio Mohasebat
آخرین به‌روزرسانی: 2026-12-27 — REV186 / اجرای T02ADV در محیط Python ماشین‌حساب با نتیجه 6/6

## مرجع و مخزن
- کاربر صریحاً تأیید کرده REV185 در Project Sources جایگزین نسخه قبل شده است؛ مبنای این بازنگری Project Sources=REV185؛ REV186 پس از جایگزینی دستی کاربر جاری می‌شود.
- Master جاری GitHub: `docs/MASTER_REFERENCE_CASIO_REV186.md`؛ نسخه کامل REV185 حفظ و الحاقیه 214 افزوده شد؛ read-back عنوان، وضعیت جاری، نتیجه 6/6 و انتهای فایل انجام شد.
- مخزن انحصاری: `EngBehroozNabizad/CASIO-Mohasebat`؛ مالک `EngBehroozNabizad`؛ branch `main`؛ push=true.
- **الزام دائمی: هر پیشرفت معنادار باید با سورس واقعی، تست، نتیجه واقعی، خطا/محدودیت و گام بعدی در همین مخزن commit و از GitHub بازخوانی شود. RASTA هرگز جایگزین مخزن Casio نیست.**
- هیچ تغییری در مخزن `EngBehroozNabizad/RASTA` انجام نشده است.

## T02 — وضعیت برنامه و دروازه FX-CG50

### نتیجه جدید T02COMPAT (گزارش مستقیم کاربر)
- هر 17 probe در محیط Python ماشین‌حساب PASS شده‌اند؛ هیچ شکست/خطایی گزارش نشده است.
- متن کامل خروجی خام و نوع محیط اجرا (شبیه‌ساز یا سخت‌افزار فیزیکی) در پیام کاربر مشخص نشده؛ نتیجه با همین قید ثبت می‌شود.
- T02ADV.py با شش سناریوی نماینده ساخته شده؛ CI میزبان 150 تست OK و T02ADV=6/6 PASS. کاربر اجرای آن را در محیط Python ماشین‌حساب 6/6 موفق گزارش کرده است.

### سورس میزبان و نسخه ماشین‌حساب
- هسته میزبان: `src/casio_structural/frame2d.py`؛ 71 تست اصلی.
- `calculator/fx_cg50/T02CORE.py`: 30,067 کاراکتر، 732 خط، ASCII-only؛ تنها import ماژولی `math`.
- `calculator/fx_cg50/T02CHECK.py`: 2,171 کاراکتر، 75 خط، سه مدل بسته.
- `calculator/fx_cg50/T02COMPAT.py`: 1,680 کاراکتر، 46 خط، 17 آزمون builtin/رفتار.
- `calculator/fx_cg50/T02ADV.py`: 4,151 کاراکتر، 133 خط، شش آزمون نماینده مسیرهای پیشرفته.
- تست‌های FX-CG50 در GitHub شامل رگرسیون قبلی و تست حذف builtin enumerate هستند؛ تست harness مستقل T02COMPAT نیز در `tests/test_fx_cg50_compat_probe.py` ثبت شده است.

### نتیجه اجرای واقعی گزارش‌شده در محیط Python ماشین‌حساب
کاربر نسخه اصلاح‌شده T02CORE را در حافظه محیط Python ماشین‌حساب قرار داد و T02CHECK را اجرا کرد. خروجی گزارش‌شده:
```text
T02 FX-CG50 CORE CHECK
CANTILEVER: PASS -0.00675 -0.003375
SIMPLE BEAM: PASS -0.0020833333333333333333 2000.0 2000.0
TWO-SPAN BEAM: PASS 1500.0 5000.0 1500.0000000000001
RESULT: 3 / 3
ALL CHECKS PASSED
```
- هر سه مدل PASS؛ خطای `NameError: name 'enumerate' is not defined` تکرار نشد؛ import ماژول 732 خطی از طریق T02CHECK موفق گزارش شد.
- نوع شاهد: گزارش مستقیم کاربر. از متن به‌تنهایی مشخص نیست محیط شبیه‌ساز بوده یا سخت‌افزار فیزیکی؛ بنابراین اجرای مستقل روی دستگاه فیزیکی ادعا نمی‌شود.
- این سه smoke test فقط مسیرهای مشخص را پوشش می‌دهند و اعتبارسنجی جامع مهندسی نیستند.

### نتیجه اجرای T02ADV در محیط Python ماشین‌حساب (گزارش مستقیم کاربر)
- کاربر اجرای T02ADV.py را با نتیجه 6/6 موفق گزارش کرد.
- متن خام خروجی، زمان اجرا، نسخه runtime و نوع محیط (شبیه‌ساز یا سخت‌افزار فیزیکی) مشخص نشده است.
- این نتیجه اجرای محیط هدف، جدا از CI میزبان ثبت می‌شود و به معنی اعتبارسنجی مستقل جامع نیست.

### نتیجه میزبان
- GitHub Actions Run 51787010463 / Job 160099370001؛ Ubuntu 26.04، CPython 3.13.18.
- فرمان `python -m unittest discover -s tests -v`؛ خروجی 146 تست، 0.039s، OK.
- T02CHECK روی میزبان 3/3 PASS و py_compile موفق.
- T02COMPAT در CPython 3.13.5: 17/17 PASS؛ تست harness دو مورد، 0.002s، OK. برای این دو تست جدید CI GitHub گزارش نشده است؛ آن‌ها اجرای محلی میزبان‌اند.

### ممیزی سازگاری و گام بعد
- T02CORE علاوه بر _enumerate از all، any، map، sorted، sum، zip، set، max(key=)، isinstance، type، dict.keys/items/get، tuple و range استفاده می‌کند.
- اجرای T02COMPAT.py در محیط Python ماشین‌حساب با 17/17 PASS و بدون شکست، طبق گزارش مستقیم کاربر انجام شده است؛ نوع محیط دقیق (شبیه‌ساز/فیزیکی) از گزارش مشخص نیست.
- اقدام بعدی: انتقال و اجرای فقط `T02ADV.py` در همان پوشه Python ماشین‌حساب؛ انتظار 6/6 PASS. T02CORE و T02CHECK بدون تغییر بمانند.
- T02CORE با OPEN در Script Editor باز نشود؛ اجرای آن از طریق import در درایور انجام شود.

### محدودیت‌ها و کارهای باز اجباری
1. طراحی و اجرای حالات مرزی و ترکیبی برای شاخه‌های پیشرفته T02.
2. benchmark زمان/حافظه با APIهای واقعاً موجود در محیط Python ماشین‌حساب.
3. آماده‌سازی موازی بانک داده 56 سؤال (متن/شکل/واحد/ورودی/پاسخ مرجع)، بدون حدس داده‌های مفقود.
4. ساخت و آزمون رابط ورود داده برای زیرتیپ‌های واقعی T02.
5. اجرای رگرسیون end-to-end تمام 56 سؤال پس از benchmark و آماده‌شدن رابط؛ ثبت اختلاف و مرجع مستقل هر سؤال.
6. اعتبارسنجی مستقل جامع مهندسی و ثبت فرض‌ها/محدودیت‌ها.
7. تا تکمیل این موارد، T02 برای استفاده آزمونی تأیید نمی‌شود؛ شروع T09 و خرید FX-CG50 متوقف است.

## ClassPad 330
- طبق تصمیم کاربر و DEC-0013، مسیر ClassPad 330 به‌دلیل نداشتن Python و ریسک CPBasic کاملاً متوقف است.
- فایل‌ها و گزارش‌های ClassPad فقط سابقه تاریخی‌اند؛ نصب، توسعه، تست و benchmark جدید انجام نشود مگر با تصمیم صریح جدید کاربر.

## فایل‌ها و گزارش‌های جاری
- `docs/T02_FXCG50_PORT.md`
- `calculator/fx_cg50/README_FA.txt`
- `calculator/fx_cg50/T02COMPAT.py`
- `tests/test_fx_cg50_compat_probe.py`
- `tests/test_fx_cg50_advanced_probe.py`
- `test-reports/T02_FXCG50_DEVICE_SMOKE_2026-12-27.md`
- `test-reports/T02_FXCG50_COMPAT_PROBE_2026-12-27.md`
- `test-reports/T02_FXCG50_COMPAT_DEVICE_RESULT_2026-12-27.md`
- `test-reports/T02_FXCG50_ADVANCED_HOST_2026-12-27.md`
- `test-reports/T02_FXCG50_ADVANCED_DEVICE_RESULT_2026-12-27.md`
- `logs/2026-12-27-t02-advanced-device-result.md`
- `logs/2026-12-27-t02-advanced-probe.md`
- `calculator/fx_cg50/T02ADV.py`
- `tests/test_fx_cg50_advanced_probe.py`
- `logs/2026-12-27-t02-compat-device-result.md`
- `logs/2026-12-27-t02-fxcg50-device-smoke.md`
- `decisions/DEC-0013-fx-cg50-primary-classpad-suspended.md`

## نقطه توقف
T02COMPAT طبق گزارش کاربر 17/17 PASS و T02ADV در محیط Python ماشین‌حساب طبق گزارش کاربر 6/6 PASS شده‌اند. گام بعد تست حالات مرزی/ترکیبی و benchmark سرعت/حافظه است. آماده‌سازی داده‌های 56 سؤال می‌تواند موازی شروع شود؛ اجرای end-to-end پس از benchmark و آماده‌شدن رابط ورود داده انجام می‌شود. ClassPad متوقف؛ T09 و خرید FX-CG50 تا عبور از دروازه‌های T02 متوقف‌اند.

