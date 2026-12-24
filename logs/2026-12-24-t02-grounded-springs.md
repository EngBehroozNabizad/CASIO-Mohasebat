# گزارش نشست — 2026-12-24 — T02 Milestone 0.4 / فنرهای گره‌ای متصل به زمین

## نقطه شروع و بازیابی

- کاربر تأیید کرد MASTER_REFERENCE_CASIO_REV167.md در Project Sources جایگزین نسخه قبل شده است.
- REV167 به‌طور کامل از فایل بارگذاری‌شده خوانده شد.
- مخزن دقیق EngBehroozNabizad/CASIO-Mohasebat، مالک EngBehroozNabizad، شاخه main و مجوز push=true کنترل شد.
- HEAD قبل از توسعه این نشست: 4a83a862c05b272630bc26c3045e67c9de7aeec8.
- سورس جاری T02، تست 22‌تایی، API، README ماژول، README، PROJECT_STATUS و گزارش‌های release از GitHub خوانده شدند. RASTA دست‌نخورده باقی ماند.

## تصمیم معماری فنرها

- در این milestone فقط فنرهای گره‌ای متصل به زمین ثابت پشتیبانی می‌شوند.
- فنر بین دو گره و فنر انتهای عضو در دامنه این API نیستند.
- فنر انتقالی: {'node': id, 'type': 'translational', 'k': positive_finite, 'angle_rad': theta}.
- angle_rad بر حسب رادیان و از محور سراسری +X پادساعتگرد است؛ اجباری است و زاویه محلی عضو نیست.
- بردار واحد فنر e=(cos(theta),sin(theta))، تغییرشکل delta=ux*c+uy*s، سختی سراسری k[[c²,cs],[cs,s²]] و نیروی بازگرداننده وارد بر گره -k*delta*e است.
- فنر دورانی: {'node': id, 'type': 'rotational', 'k': positive_finite} حول DOF سراسری rz، با واحد moment/radian و لنگر بازگرداننده -k*rz.
- چند فنر هم‌زمان در یک گره مجازند؛ سختی‌ها و نیروها جمع می‌شوند.
- ورودی k باید عددی، متناهی، مثبت و غیر Boolean باشد. شناسه گره باید در مدل موجود باشد. برای فنر انتقالی زاویه متناهی الزامی است.
- نیروی بازگرداننده و مؤلفه‌های سراسری در spring_forces با حفظ ترتیب ورودی گزارش می‌شوند.
- مونتاژ فنرها پیش از بررسی DOFهای دورانی release‌شده انجام می‌شود؛ فنر دورانی می‌تواند DOF دورانی آزادشده در انتهای عضو را فعال نگه دارد. مکانیزم‌های آزاد دیگر نباید پنهان شوند.

## پیاده‌سازی و commitها

- src/casio_structural/frame2d.py: پیاده‌سازی فنرها؛ سپس hardening شناسایی گره نامعتبر/غیرقابل hash و رد آن با StructuralError.
  - commit اولیه: c2fee5c7391b4ab68a3cd93cd64ac02c36b67abb
  - commit hardening: d72b7891efe466b4f9ebef57dd0070d59b18e1a7
  - Blob نهایی: 1a5c39131b895d17dfff07289d9cc435b233d666
- tests/test_frame2d.py: 9 تست جدید؛ مجموع 31 متد تست. در تست ورودی نامعتبر، شناسه گره غیرقابل hash و سختی Boolean نیز افزوده شدند.
  - commit اولیه: 37592e7ea53e4cafd53d3fe96e7d7b9ee9b2f78b
  - commit سخت‌سازی تست: c34f992f9d7c514b136691ce763abda1f9e82435
  - Blob نهایی: 9f01ee38edf09895c261af48d8ad4b19510f5097
- src/T02.py: عنوان و وضعیت Milestone 0.4؛ commit 57caf0d6828086477ba4c0bbfec753309534a1d5؛ Blob 8bec0f8ca9e3147ddf7cc233755ef318dd0e6677.
- .github/workflows/t02-host-tests.yml: workflow میزبان برای test و py_compile؛ commit 87ba1c4713fde11a09ec6812ae9407140f48108d؛ Blob b2198d4eabdcdae9db0c060c698e1ae4fc3b82f0.
- API: docs/T02_MEMBER_LOADS_API.md؛ قرارداد فنرها، واحدها، فرمول، خروجی، محدودیت‌ها و تعامل با release در این نشست تکمیل شد.
- README ماژول، README تست و گزارش/اسناد وضعیت نیز باید به‌روز و read-back شوند؛ SHAهای نهایی آن‌ها در Master این نشست درج خواهند شد.

## اجرای واقعی و شواهد

- Workflow: T02 Host Regression؛ run ID 51581425080؛ job ID 159424142571؛ conclusion: success.
- runner: Ubuntu 26.04.1؛ CPython 3.13.18.
- commit checkout شده در runner: c34f992f9d7c514b136691ce763abda1f9e82435.
- فرمان تست: PYTHONPATH=src python -m unittest discover -s tests -v.
- خروجی مشاهده‌شده: 31 تست مجزا با ok، سپس Ran 31 tests in 0.008s، OK.
- فرمان compile: python -m py_compile src/T02.py src/casio_structural/__init__.py src/casio_structural/frame2d.py tests/test_frame2d.py؛ گام CI با conclusion success بسته شد.
- اجرای موفق فوق شامل آخرین اصلاحات سخت‌سازی ورودی‌هاست؛ run قبلی از مدرک نهایی استفاده نمی‌شود.

## بررسی تحلیلی مستقل محدود

با محاسبه جداگانه روابط بسته فنر (نه حل‌گر FEM مستقل):
- P=1200، k=300 ⇒ ux=4 و نیروی بازگرداننده -1200.
- M=60، kr=30 ⇒ rz=2 rad و لنگر بازگرداننده -60.
- فنر مایل 60 درجه با k=800: Kxx=200، Kxy=346.4101615 و Kyy=600؛ در حالت uy مقید و Fx=200، ux=1 و عکس‌العمل قائم 346.4101615.
- عضو محوری با سختی EA/L=50 موازی فنر k=50 تحت بار100: تغییرمکان 1 و سهم نیروی هرکدام 50.
- این کنترل‌ها نمونه‌ای و محدودند؛ تطبیق با نرم‌افزار FEM مستقل یا اعتبارسنجی جامع مهندسی انجام نشده است.

## وضعیت تفکیکی

- نوشته‌شده و در GitHub ثبت‌شده: بله؛ سورس فنر، تست، نقطه ورود، workflow و مستندات متناظر.
- read-back: سورس، تست، نقطه ورود و workflow از GitHub خوانده و SHA/markerها بررسی شدند؛ مستندات/گزارش‌ها و Master در پایان نشست باید با همان روش کنترل شوند.
- اجرا: GitHub Actions، 31/31 PASS و py_compile موفق.
- اعتبارسنجی مستقل: کنترل عددی چند رابطه بسته، محدود؛ نه اعتبارسنجی جامع یا نرم‌افزار مرجع.
- FX-CG50/MicroPython 1.9.4: اجرا نشده.
- رگرسیون 57 سؤال T02: اجرا نشده.
- benchmark حافظه/سرعت و سخت‌افزار واقعی: اجرا نشده.

## گام بعدی

1. read-back کامل همه فایل‌های مستندات جدید و همگام‌سازی README و PROJECT_STATUS.
2. ثبت Master کامل REV168، بازخوانی کامل، حذف REV167 از docs و ارائه لینک Blob؛ Project Sources فعلاً REV167 است تا کاربر REV168 را دستی جایگزین کند.
3. توسعه بعدی T02: MPC دقیق اعضای صلب و عضو خرپایی مستقل؛ پس از تثبیت هسته، سازگاری MicroPython/FX-CG50، رگرسیون 57 سؤال و benchmark.
