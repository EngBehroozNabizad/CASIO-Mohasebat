# DEC-0006 — MPC دقیق برای لینک‌های صلب در T02

تاریخ: 2026-12-24  
وضعیت: تصویب و پیاده‌سازی در Milestone 0.5

## تصمیم معماری

برای مدل‌سازی اتصال صلب بین گره‌ها در قاب دوبعدی، قید سینماتیکی دقیق در دستگاه کوچک‌تغییرشکل به کار می‌رود. استفاده از عضو با سختی EA/EI بسیار بزرگ یا penalty stiffness جایگزین مجاز نیست.

ورودی:
~~~python
rigid_links = [
    {'master': 0, 'slave': 1},
]
~~~

با مختصات سراسری و dx=x_s-x_m، dy=y_s-y_m، رابطه DOFها:

- ux_s = ux_m - dy*rz_m
- uy_s = uy_m + dx*rz_m
- rz_s = rz_m

این رابطه برای زاویه کوچک است و با فرض خطی بودن هندسی هسته T02 سازگار است.

## گراف لینک‌ها

- لینک‌ها باید یک directed forest بسازند.
- chain و چند slave برای یک master مجاز هستند.
- هر slave دقیقاً یک master مستقیم دارد.
- self-link، چرخه، master/slave ناموجود، ساختار malformed و slave با چند master رد می‌شوند.
- ترتیب تعریف لینک در آرایه ورودی آزاد است.

## مونتاژ و حل

تبدیل u=Tq درجات آزادی فیزیکی را به سه DOF مستقل هر root نگاشت می‌کند. مونتاژ تمام اعضا، بارها و فنرها ابتدا در دستگاه فیزیکی انجام می‌شود؛ سپس:
K_r=T^T K T
F_r=T^T F

حل روی دستگاه کاهش‌یافته انجام و displacement فیزیکی همه گره‌ها از u=Tq بازیابی می‌شود. این روش قیود را دقیق اعمال می‌کند و هیچ سختی جریمه‌ای اضافه نمی‌کند.

## تکیه‌گاه و گزارش نیرو

- restraint با هر flag=True روی slave در این milestone رد می‌شود؛ محل تکیه‌گاه باید root/master گروه باشد.
- reaction برآیندی روی rootها گزارش می‌شود؛ forceهای internal constraint در slave تفکیک و گزارش نمی‌شوند.
- global_stiffness ماتریس کامل physical و rigid_link_stiffness ماتریس reduced است.
- فنرهای انتقالی/دورانی می‌توانند در master یا slave تعریف شوند و با همان transformation به root منتقل می‌شوند.
- در مدل rigid_links، shortcut حذف DOF دورانی inactive ناشی از release اجرا نمی‌شود تا یک مکانیزم حقیقی پنهان نگردد؛ تکینی سیستم کاهش‌یافته خطا می‌دهد.

## اعتبارسنجی و محدودیت

8 تست جدید شامل load/moment transfer، chain با ترتیب وارونه، multiple slaves، اتصال عضو قاب و تعادل، رد support روی slave، گراف‌های نامعتبر، spring روی slave و ترکیب rigid-link با release عضو افزوده شدند. GitHub Actions نهایی run 51586002111 با CPython 3.13.18، 39/39 PASS و py_compile موفق شد. دو CI اولیه به دلیل انتظار/هندسه نامناسب در تست frame interaction شکست خوردند و در log/report حفظ شدند؛ اجرای سوم 37/37 و اجرای چهارم/نهایی پس از دو تست مرزی 39/39 موفق بود.

این مرحله اعتبارسنجی جامع مهندسی یا تطبیق با نرم‌افزار مستقل FEM را انجام نداده است. MicroPython/FX-CG50 نیز آزمایش نشده است. امکانات پشتیبانی‌نشده: arbitrary/cyclic MPC، partial DOF constraints، multiple masters per slave، support مستقیم slave، prescribed settlement، semi-rigid links و force recovery جدا برای خود لینک.


## تست‌های مرزی پس از اجرای اولیه
- فنر انتقالی روی گره Slave باید stiffness و restoring force خود را از طریق transformation به DOFهای Root منتقل کند؛ این رفتار با یک مدل تک‌گرهی rigid-link و رابطه بسته دوران/جابه‌جایی تست شد.
- rigid-link در کنار release دورانی عضو نباید rotation گروه را از طریق inactive-DOF shortcut حذف کند؛ آزمون nonzero root rotation، صفر بودن لنگر release‌شده، نیروی محوری عضو و تعادل کلی را کنترل می‌کند.
- نتیجه: run 51586002111، 39/39 PASS و py_compile موفق؛ این فقط صحت اجرای میزبان را اثبات می‌کند.
