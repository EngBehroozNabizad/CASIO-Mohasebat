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
  - 6 تست جدید و 37 تست کل.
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
   - فرمان تست: PYTHONPATH=src python -m unittest discover -s tests -v
   - خروجی مشاهده‌شده: Ran 37 tests in 0.009s؛ 37 خطوط test ... ok؛ هیچ FAIL/ERROR.
   - فرمان compile: python -m py_compile src/T02.py src/casio_structural/__init__.py src/casio_structural/frame2d.py tests/test_frame2d.py
   - مراحل تست، compile، Job و Workflow همگی success.

## اعتبارسنجی تحلیلی محدود

- تبدیل جابه‌جایی برای dx=2، dy=1 و q_master=(4,2.5,3) به q_slave=(1,8.5,3) با رابطه مستقیم کنترل شد.
- برای گره با offset (3,3)، q_slave=(-5,11.5,3) کنترل شد.
- بار (Fx,Fy,M)=(100,0,20) در offset (2,1)، لنگر تعمیم‌یافته root برابر 20-100=-80 می‌دهد؛ واکنش تکیه‌گاه root در حالت گیردار +80 است.
- این کنترل‌ها فقط روابط کینماتیکی/بار هستند؛ اعتبارسنجی با نرم‌افزار FEM مستقل یا جامع انجام نشده است.

## وضعیت تفکیکی

- پیاده‌سازی: نوشته و در GitHub ثبت شد.
- تست‌ها: 37/37 PASS در CI نهایی.
- py_compile: موفق در همان Job.
- اعتبارسنجی مستقل: چند فرمول بسته و تعادل کلی، محدود.
- MicroPython/FX-CG50: انجام نشده.
- رگرسیون 57 سؤال T02: انجام نشده.
- benchmark حافظه/سرعت: انجام نشده.
- آزمون سخت‌افزار فیزیکی: انجام نشده.
- محدودیت‌های فعلی: directed forest تمام-DOF؛ بدون چرخه/قید جزئی، بدون support مستقیم slave، بدون settlement و بدون بازیابی نیروی داخلی لینک.

## گام بعدی

1. read-back کامل سورس/تست/مدارک Milestone 0.5 و همگام‌سازی README/PROJECT_STATUS.
2. Master REV169 کامل، راستی‌آزمایی، حذف REV168 و تحویل لینک Blob.
3. تست‌های مرزی تعامل rigid-link با release و supports؛ سپس عضو خرپایی/محوری مستقل.
4. پس از تثبیت هسته، MicroPython/FX-CG50، رگرسیون 57 سؤال و benchmark.
