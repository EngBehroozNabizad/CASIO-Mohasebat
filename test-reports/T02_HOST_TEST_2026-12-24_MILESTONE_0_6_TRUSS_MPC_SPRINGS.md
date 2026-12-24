# T02 Host Regression — تعامل خرپا، rigid-link و فنرهای Root/Slave

تاریخ: 2026-12-24  
Milestone: 0.6 — تکمیل اعتبارسنجی تعامل قابلیت‌ها

## دامنه تغییر
هیچ تغییری در الگوریتم اجرایی حل‌گر ایجاد نشد. سه تست رگرسیون جدید به `tests/test_frame2d.py` افزوده شد تا تعامل خرپای مستقل با چند گروه rigid-link، فنرهای گره‌ای و کنترل مکانیزم‌ها بررسی شود.

## تست‌های افزوده‌شده
1. `test_truss_between_independent_rigid_link_groups_with_root_and_slave_springs`
   - دو گروه صلب مستقل با Rootهای 0 و 2 و Slaveهای 1 و 3.
   - خرپای افقی بین دو Slave با `E=2000`، `A=1` و `L=4`؛ بنابراین `EA/L=500`.
   - فنر انتقالی روی Slave 3 با `k=200` در راستای +X و فنر دورانی روی Root 2 با `k_r=100`.
   - لنگر اعمالی Root 2 برابر 80.
   - سختی تعمیم‌یافته دوران Root 2 برابر 500+200+100=800؛ دوران مورد انتظار 0.1 rad.
   - نیروی محوری خرپا در قرارداد خروجی (کشش مثبت) برابر -50؛ نیروی فنر انتقالی +20؛ لنگر بازگرداننده فنر دورانی -10.
   - واکنش‌های مورد انتظار Root 0: نیروی X برابر +50 و لنگر برابر -50؛ واکنش X در Root 2 برابر -70.
   - تعادل نیروی افقی و لنگر کل نیز در تست کنترل می‌شود.
2. `test_truss_rigid_link_combination_does_not_hide_common_rotation_mechanism`
   - دو گروه صلب با انتقال‌های Root مقید و دوران هر دو Root آزاد.
   - یک خرپای محوری افقی فقط اختلاف دوران دو گروه را مقید می‌کند؛ دوران مشترک بدون انرژی باقی می‌ماند.
   - انتظار: `StructuralError` برای دستگاه تکین/مکانیزم آزاد.
3. `test_truss_rigid_link_rejects_support_on_slave`
   - اعمال قید فعال مستقیم روی Slave در مدلی با دو گروه صلب و یک خرپا.
   - انتظار: `StructuralError` مطابق قرارداد MPC.

## اجرای واقعی GitHub Actions
- Repository: `EngBehroozNabizad/CASIO-Mohasebat`
- Branch: `main`
- Commit تست: `81d3f888f296056c62fb1a45f8893690ca76daf7`
- Workflow: `T02 Host Regression`
- Run ID: `51641179574`
- Job ID: `159623979083`
- لینک: https://github.com/EngBehroozNabizad/CASIO-Mohasebat/actions/runs/51641179574
- محیط: Ubuntu runner، CPython 3.13.18
- فرمان تست: `PYTHONPATH=src python -m unittest discover -s tests -v`
- خروجی مشاهده‌شده: `Ran 52 tests in 0.013s` و `OK`.
- فرمان کامپایل: `python -m py_compile src/T02.py src/casio_structural/__init__.py src/casio_structural/frame2d.py tests/test_frame2d.py`
- مرحله تست و مرحله compile، Job و Workflow همگی با `conclusion=success` پایان یافتند.

## ثبت و بازخوانی
- Commit افزودن تست‌ها: `81d3f888f296056c62fb1a45f8893690ca76daf7`.
- Blob تست پس از read-back: `d6cc0026ad7e7438d1f15a0acb2d9f73e925f23c`.
- Commit به‌روزرسانی قرارداد API: `b8a7294b160cd52603b5daee9efb679f23c9115f`.
- Blob API پس از read-back: `befc1d988db08377123fd00bf06e9367c88113a1`.
- تصمیم معماری/اعتبارسنجی در `decisions/DEC-0008-truss-rigid-link-spring-interaction.md` ثبت شد.

## تفکیک وضعیت
- نوشته‌شده: سه تست جدید و توضیح تعامل در قرارداد API.
- بازخوانی‌شده: فایل تست پس از commit؛ هر سه نام تست و تعداد 52 متد کنترل شد. بازخوانی قرارداد API و اسناد تکمیلی در چرخه ثبت انجام می‌شود.
- واقعاً اجراشده: 52/52 تست میزبان و py_compile در GitHub Actions موفق.
- اعتبارسنجی تحلیلی مستقل: پاسخ بسته 0.1 rad، نیروی محوری -50، فنر +20، فنر دورانی -10 و تعادل کلی با دست از ماتریس معادل بررسی و در assertions تثبیت شد. این اعتبارسنجی محدود است و جایگزین مقایسه با حل‌گر FEM مستقل نیست.
- تغییر سورس حل‌گر: انجام نشد.
- MicroPython/FX-CG50، سخت‌افزار واقعی، رگرسیون 57 سؤال، benchmark سرعت/حافظه و تطبیق با نرم‌افزار FEM مستقل: انجام نشده‌اند.

## نقطه توقف بعدی
1. بررسی تکمیلی چند خرپا و شبکه خرپایی در چند گروه rigid-link و spring؛ به‌ویژه کنترل تعادل، واکنش‌های Root و حالت‌های مکانیزمی پیچیده‌تر.
2. سپس طراحی مستند تغییرشکل‌های تحمیلی/حرارتی برای قاب و خرپا، با بردار بار معادل و بازیابی نیرو.
3. بعد از آن، تعریف دقیق فرض‌های تحلیل مرتبه دوم و تفکیک P-Delta/P-delta پیش از هر پیاده‌سازی.
