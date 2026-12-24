# گزارش نشست — 2026-12-24 — T02 Milestone 0.5 / MPC دقیق لینک صلب

## نقطه شروع و بازیابی

- کاربر تأیید کرد REV168 جایگزین نسخه قبل در Project Sources شده است.
- REV168 از فایل Project Sources در دسترس نشست بازیابی شد؛ الحاقیه 196 و نقطه توقف MPC دقیق مطالعه شد.
- مخزن دقیق EngBehroozNabizad/CASIO-Mohasebat، مالک EngBehroozNabizad، شاخه main و push=true تأیید شد.
- HEAD پیش از توسعه: 7cf8f939fd13547126b3930e213e2cd3ee795002.
- سورس واقعی T02، 31 تست، API، README، PROJECT_STATUS و گزارش‌ها از GitHub خوانده شدند. RASTA دست‌نخورده باقی ماند.

## تصمیم معماری MPC

- قابلیت جدید rigid_links یک قید سینماتیکی کامل صفحه‌ای برای اتصال صلب گره Master و Slave است، نه یک عضو با EA/EI بسیار بزرگ و نه روش penalty.
- ورودی: فهرست دیکشنری‌های {'master': node_id, 'slave': node_id}.
- بازوی هندسی از مختصات واقعی global nodes محاسبه می‌شود:
  dx=x_slave-x_master، dy=y_slave-y_master.
- روابط small-rotation:
  ux_s=ux_m-dy*rz_m
  uy_s=uy_m+dx*rz_m
  rz_s=rz_m
- این‌ها روابط سینماتیکی خطی‌شده سازگار با تحلیل تغییرشکل کوچک قاب دوبعدی هستند؛ چرخش‌های محدود هندسی/غیرخطی مدل نمی‌شوند.
- لینک‌ها باید یک directed forest تشکیل دهند: chain و چند slave برای یک master مجاز است؛ هر slave فقط یک master مستقیم دارد؛ cycle، self-link و گره ناموجود/نامعتبر رد می‌شود.
- ترتیب تعریف لینک در ورودی مهم نیست؛ زنجیره با حل topological مرحله‌ای ساخته می‌شود.
- دستگاه فیزیکی با u=Tq به دستگاه ریشه‌ها کاهش می‌یابد: K_r=T^T K T و F_r=T^T F.
- اعضا، بارهای گره‌ای، بارهای معادل عضو و فنرهای گره‌ای همه در دستگاه فیزیکی مونتاژ می‌شوند و سپس کاهش می‌یابند.
- قید تکیه‌گاهی True فقط روی root/master پذیرفته می‌شود؛ قید مستقیم روی slave رد می‌شود. این محدودیت برای شفافیت و صحت توزیع واکنش‌ها انتخاب شده است.
- واکنش‌ها در گره‌های root گزارش می‌شوند؛ نیروهای قید داخلی در slave جداگانه بازیابی نمی‌شوند.
- global_stiffness ماتریس فیزیکی کامل باقی می‌ماند؛ rigid_link_stiffness ماتریس کاهش‌یافته را ارائه می‌کند.
- فنر روی گره slave قابل استفاده است و اثر آن از طریق T به ریشه منتقل می‌شود.
- منطق inactive released rotation در مدل دارای rigid_links اجرا نمی‌شود؛ درجات آزادی آزاد واقعی باید با تشخیص تکینی حل‌گر مشخص شوند و پنهان نشوند.

## پیاده‌سازی و commitها

- src/casio_structural/frame2d.py:
  - ساخت تبدیل rigid-link tree با استفاده از مختصات و تبدیل بازوی صلب.
  - ساخت ماتریس T از DOFهای فیزیکی به DOFهای ریشه.
  - کاهش K و F با congruence / virtual work.
  - solve در دستگاه کاهش‌یافته؛ بازیابی تغییرمکان فیزیکی تمام گره‌ها.
  - واکنش برآیندی rootها؛ حفظ K فیزیکی در global_stiffness و افزودن rigid_link_stiffness.
  - رد قید تکیه‌گاهی مستقیم روی slave.
  - commit: 623050a794f33c064686600c206c8fe04386a3a0؛ Blob نهایی: 72eb6175c3121877c3cd3e5ae1b0bbf1f3d06467.
- tests/test_frame2d.py:
  - در مرحله اول 6 تست جدید و 37 تست کل؛ سپس دو تست مرزی spring-on-slave و rigid-link+release افزوده شد؛ مجموع نهایی 39 تست.
  - دو نسخه اولیه تست frame interaction به دلیل هندسه/انتظار نادرست شکست خوردند؛ هر دو اجرای ناموفق ثبت شدند و برای قبولی ظاهری پنهان نشدند.
  - نسخه نهایی: slave دارای offset افقی غیرصفر، دوران master آزاد با فنر دورانی، و عضو قاب انعطاف‌پذیر با واکنش واقعی در تکیه‌گاه انتهایی.
  - commit نهایی: d65bd9251045a9433b3a3b7b4be3d0a6b2683d73؛ Blob: 0968e09034889a7076faa894e008128f8005744e.
- src/T02.py: نقطه ورود برای Milestone 0.5 به‌روزرسانی شد.
- docs/T02_MEMBER_LOADS_API.md: قرارداد rigid_links، روابط kinematics، روش reduction، قواعد supports/reactions و محدودیت‌ها اضافه شد.
- GitHub Actions: workflow موجود .github/workflows/t02-host-tests.yml اجرا شد.

## تاریخچه اجرای CI

1. Run 51584901462 / Job 159435776091 — failure در یک assert از تست frame interaction؛ هر دو سر عملاً مقید و انتظار واکنش node2 نادرست بود.
2. Run 51585043063 / Job 159436252171 — failure در همان assertion؛ dx=0 و بار قائم، دوران master را از طریق بازوی rigid-link تحریک نمی‌کرد.
3. Run 51585292109 / Job 159437096552 — success؛ commit checkout شده d65bd9251045a9433b3a3b7b4be3d0a6b2683d73؛ Ubuntu 26.04.1؛ CPython 3.13.18.
   - خروجی مشاهده‌شده: Ran 37 tests in 0.009s؛ هر 37 تست ok؛ py_compile و کل Job موفق.
4. Run نهایی 51586002111 / Job 159439432300 — success؛ commit checkout شده b671adf194834624725c147564f5ca3861427306؛ Ubuntu 26.04.1؛ CPython 3.13.18.
   - فرمان تست: PYTHONPATH=src python -m unittest discover -s tests -v
   - خروجی مشاهده‌شده: Ran 39 tests in 0.015s؛ 39 خطوط test ... ok؛ هیچ FAIL/ERROR.
   - فرمان compile: python -m py_compile src/T02.py src/casio_structural/__init__.py src/casio_structural/frame2d.py tests/test_frame2d.py
   - مراحل تست، compile، Job و Workflow همگی success.

## اعتبارسنجی تحلیلی محدود

- تبدیل جابه‌جایی برای dx=2، dy=1 و q_master=(4,2.5,3) به q_slave=(1,8.5,3) با رابطه مستقیم کنترل شد.
- برای گره با offset (3,3)، q_slave=(-5,11.5,3) کنترل شد.
- بار (Fx,Fy,M)=(100,0,20) در offset (2,1)، لنگر تعمیم‌یافته root برابر 20-100=-80 می‌دهد؛ واکنش تکیه‌گاه root در حالت گیردار +80 است.
- این کنترل‌ها فقط روابط کینماتیکی/بار هستند؛ اعتبارسنجی با نرم‌افزار FEM مستقل یا جامع انجام نشده است.

## وضعیت تفکیکی

- پیاده‌سازی: نوشته و در GitHub ثبت شد.
- تست‌ها: در CI میانی 37/37 PASS؛ پس از افزودن دو تعامل مرزی، اجرای نهایی 39/39 PASS در Run 51586002111.
- py_compile: موفق در همان Job.
- اعتبارسنجی مستقل: چند فرمول بسته و تعادل کلی، محدود.
- MicroPython/FX-CG50: انجام نشده.
- رگرسیون 57 سؤال T02: انجام نشده.
- benchmark حافظه/سرعت: انجام نشده.
- آزمون سخت‌افزار فیزیکی: انجام نشده.
- محدودیت‌های فعلی: directed forest تمام-DOF؛ بدون چرخه/قید جزئی، بدون support مستقیم slave، بدون settlement و بدون بازیابی نیروی داخلی لینک.

## گام بعدی

1. read-back کامل سورس/تست/مدارک Milestone 0.5 و همگام‌سازی README/PROJECT_STATUS؛ دو تست spring-on-slave و rigid-link+release نیز با 39/39 PASS بسته شدند.
2. Master REV169 کامل، راستی‌آزمایی، حذف REV168 و تحویل لینک Blob.
3. تست‌های مرزی تعامل rigid-link با release و supports؛ سپس عضو خرپایی/محوری مستقل.
4. پس از تثبیت هسته، MicroPython/FX-CG50، رگرسیون 57 سؤال و benchmark.


## آزمون‌های مرزی تکمیلی MPC و تعامل فنر/release

دو تست پس از اجرای 37/37 اضافه شدند:

1. فنر انتقالی روی گره Slave:
   - Root در مختصات (0,0)، Slave در (2,1)، rigid link از Root به Slave.
   - DOFهای انتقالی Root مقید، دوران Root آزاد؛ گشتاور گره‌ای 50 و فنر انتقالی روی Slave در راستای global +X با k=100.
   - خروجی مورد انتظار از رابطه سینماتیکی: rz_root=0.5، ux_slave=-0.5، uy_slave=1.0، تغییرشکل فنر=-0.5، نیروی بازگرداننده Fx=+50 و واکنش انتقالی Root برابر -50.
   - تست این انتقال سختی/نیرو از فنر Slave به Root را کنترل می‌کند.

2. rigid-link همراه release عضو:
   - Root به Slave با offset عمودی 1 متصل است؛ عضو قاب از Slave به نوک عضو امتداد دارد.
   - دوران Root آزاد، فنر دورانی به زمین متصل؛ عضو در انتهای محلی ابتدا release شده است.
   - آزمون کنترل می‌کند دوران Slave از رابطه rigid-link مشتق شود، دوران Root به‌علت MPC حذف نشود، لنگر انتهایی release‌شده تقریباً صفر بماند، نیروی محوری عضو غیرصفر باشد و تعادل کلی نیرو/لنگر با لنگر فنر برقرار شود.

نتیجه واقعی CI نهایی پس از این دو تست:
- Run ID: 51586002111؛ Job ID: 159439432300.
- commit checkout: b671adf194834624725c147564f5ca3861427306.
- Python: CPython 3.13.18؛ Ubuntu 26.04.1.
- خروجی: Ran 39 tests in 0.015s؛ تمام 39 تست ok؛ هیچ FAIL/ERROR.
- py_compile روی T02، بسته و تست‌ها موفق؛ کل workflow/job conclusion=success.

## وضعیت نهایی آزمون

- تعداد تست‌ها: 39.
- آخرین نتیجه واقعی: 39/39 PASS.
- اجرای FX-CG50/MicroPython 1.9.4 همچنان انجام نشده؛ موفقیت CI میزبان را نباید به ماشین‌حساب تعمیم داد.
- اعتبارسنجی مستقل FEM جامع انجام نشده؛ کنترل‌ها محدود به روابط بسته/تعادل منتخب هستند.
