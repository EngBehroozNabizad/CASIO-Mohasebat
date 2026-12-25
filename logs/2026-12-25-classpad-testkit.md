# گزارش نشست ClassPad 330 — بسته آزمون اولیه و مسیر نصب — 2026-12-25

## تأیید Master
کاربر صریحاً اعلام کرد REV179 در Project Sources جایگزین نسخه قبل شده است؛ Project Sources اکنون REV179 است.

## کنترل GitHub پیش از ثبت
- مقصد: EngBehroozNabizad/CASIO-Mohasebat
- مالک: EngBehroozNabizad
- شاخه: main
- مجوز push: true
- HEAD پیش از این ثبت: f40b17e20bfc5f0379811e3added9c980a4de71a

## کارهای انجام‌شده
- بسته متنی اولیه Program در calculator/classpad330/ نوشته شد: README_FA.txt، CPTEST1.txt، CPTEST2.txt، CPADD.txt، CPTEST3.txt، CPBEAM1.txt.
- نحو For در CPTEST3 پس از بررسی راهنمای رسمی به شکل `For 1⇒I To 5 Step 1` اصلاح شد.
- README، PROJECT_STATUS، سند امکان‌سنجی و DEC-0012 به‌روزرسانی شدند.
- تمام فایل‌های ایجاد/ویرایش‌شده پس از ثبت از GitHub بازخوانی شدند؛ جزئیات SHAها در commit history قابل مشاهده است.

## منبع رسمی نصب
- صفحه Windows 10 Compatibility Casio (Sep. 2015): https://support.casio.com/en/support/information.php?cid=004&pid=655
- Trial نسخه ClassPad Manager 3.06 در ردیف ClassPad 300/330 برای 32/64-bit فهرست شده است.
- Update 3.06.3000 نیز در همان صفحه فهرست شده؛ ابتدا باید Trial پایه نصب شود.
- جدول Windows 8/8.1: https://support.casio.com/en/support/information.php?cid=004&pid=17
- هیچ تضمینی برای Windows 11 از این جداول به دست نمی‌آید.

## کدهای آزمون و انتظارها
- CPTEST1: ورودی 12 و 7؛ خروجی مورد انتظار 19.
- CPTEST2 با CPADD: ورودی 12 و 7؛ خروجی مورد انتظار 19 و پیام PASS.
- CPTEST3: جمع 1 تا 5؛ خروجی مورد انتظار 15 و پیام PASS.
- CPBEAM1: P=1000 N، L=2 m، E=2e11 Pa، I=8e-6 m^4؛ delta=0.0016666666667 m و theta=0.00125 rad.

## وضعیت واقعی
- نوشته‌شده: بله.
- ثبت‌شده در GitHub: بله.
- بازخوانی/read-back: بله.
- اجرا در ClassPad Manager: خیر.
- اجرا روی ClassPad 330 فیزیکی: خیر.
- اعتبارسنجی مستقل مهندسی: هنوز انجام نشده؛ CPBEAM1 فقط انتظار بسته تحلیلی دارد.

## نقطه توقف
ابتدا نسخه دقیق Windows کاربر (Windows 10 یا 11 و 32/64-bit) مشخص شود؛ سپس راهنمای دقیق دریافت و نصب از صفحه رسمی ارائه شود. پس از نصب موفق، فقط CPTEST1 اجرا شود و نتیجه واقعی قبل از رفتن به تست بعدی دریافت گردد.
