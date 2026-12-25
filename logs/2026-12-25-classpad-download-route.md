# گزارش نشست ClassPad 330 — اصلاح مسیر دانلود رسمی — 2026-12-25

## تأیید Master و نقطه شروع
- کاربر صریحاً اعلام کرد REV180 در Project Sources جایگزین نسخه قبل شده است؛ بنابراین Project Sources برابر REV180 است.
- مقصد GitHub: EngBehroozNabizad/CASIO-Mohasebat؛ مالک EngBehroozNabizad؛ شاخه main؛ مجوز push=true.
- HEAD پیش از ثبت: b814ee629cdd1c75a2c8f61bbdfa9a734a5e0e9e.
- Master جاری پیش از این نشست: docs/MASTER_REFERENCE_CASIO_REV180.md؛ Blob 4b834778fb192d664badd18a667d74f7373fead4.

## اصلاح برداشت از علامت *4
- صفحه رسمی Windows 10 (Sep. 2015) در ردیف ClassPad 300/330، Trial نسخه 3.06 را برای ستون‌های 32 و 64 بیتی فهرست می‌کند.
- متن *4 فقط توصیه DPI را بیان می‌کند: Smaller–100% (default)؛ خارج از آن ممکن است نمایش درست نباشد. *4 نه لینک دانلود است و نه علامت عدم سازگاری.
- صفحه Windows 8/8.1 نیز برای ردیف ClassPad 300/330، ClassPad Manager 3.06.2000 و Trial 3.06 را فهرست می‌کند.
- صفحات Compatibility ماهیت جدول سازگاری دارند؛ لینک‌های "Image" در جدول آیکون وضعیت سازگاری‌اند، نه فایل نصب‌کننده. بنابراین کاربر از همان صفحه لینک دانلود مستقیم پیدا نکرده و این رفتار قابل توضیح است.

## مسیر دانلود رسمی کشف‌شده
- وب‌سایت رسمی Casio Education، ClassPad Manager for ClassPad Series را برای ClassPad 330 PLUS و ClassPad 300/330 در بخش Software for Computer فهرست می‌کند و بخش Download Resources را معرفی می‌کند.
- FAQ رسمی Casio Education برای دریافت نسخه 64-bit می‌گوید باید حساب رایگان ساخت و وارد شد؛ سپس از Download Service استفاده کرد:
  https://edu.casio.com/download_service/download/class.php
- FAQ مذکور درباره تبدیل نسخه دارای مجوز 32-bit (OS 3.0 یا بالاتر) به 64-bit است و می‌گوید نصب‌کننده 64-bit در آن مسیر install key می‌خواهد که از CD اصلی 32-bit برداشته می‌شود. این دستورالعمل را نباید با دریافت Trial 90 روزه یکی فرض کرد.
- برای کاربر فاقد CD/کلید، فقط مسیر Trial رسمی باید انتخاب شود. اگر پورتال پس از ورود صرفاً نصب‌کننده‌ای بخواهد که کلید CD طلب می‌کند، نصب را متوقف می‌کنیم و از Casio درباره Trial قابل دریافت/فعال‌سازی برای 64-bit سؤال می‌کنیم؛ از mirror غیررسمی استفاده نمی‌شود.
- منبع Compatibility Windows 10 مربوط به Sep. 2015 است؛ سازگاری Windows 11 هنوز احراز نشده است.

## منابع رسمی
1. Windows 10 compatibility: https://support.casio.com/en/support/information.php?cid=004&pid=655
2. Windows 8/8.1 compatibility: https://support.casio.com/en/support/information.php?cid=004&pid=17
3. Casio Education products/classroom: https://edu.casio.com/products/classroom/
4. Download service: https://edu.casio.com/download_service/download/class.php
5. FAQ درباره 64-bit و install key: https://casioeducation.shriro.com.au/ufaqs/classpad-manager-for-windows-64-bit/

## وضعیت واقعی
- بازخوانی Master REV180 و اسناد مرتبط از GitHub: انجام شد.
- تفسیر *4 بر اساس متن رسمی: انجام شد.
- شناسایی مسیر رسمی Education Download Service و نیاز به حساب: انجام شد.
- دریافت installer توسط کاربر: هنوز انجام نشده.
- نصب/فعال‌سازی روی Windows کاربر: انجام نشده.
- اجرای برنامه‌های آزمایشی: انجام نشده.
- اعتبارسنجی مستقل: انجام نشده.

## گام بعد
1. نسخه دقیق Windows و معماری سیستم کاربر مشخص شود.
2. کاربر وارد حساب رایگان Casio Education شود (یا حساب بسازد) و Download Service را باز کند.
3. فقط Trial قدیمی ClassPad Manager 3.06 مربوط به ClassPad 300/330 انتخاب شود؛ محصول جدید Subscription برای fx-CP400 انتخاب نشود.
4. اگر install key از CD درخواست شد، متوقف شود و وضعیت را گزارش کند؛ هیچ کلید یا فایل غیررسمی پیشنهاد نمی‌شود.
5. پس از دریافت installer رسمی، پیش از نصب نسخه/نام فایل و ناشر بررسی شود.

**هیچ دانلود، نصب یا اجرای واقعی در این نشست انجام نشده است.**
