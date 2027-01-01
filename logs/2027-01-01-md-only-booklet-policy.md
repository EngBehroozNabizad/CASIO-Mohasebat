# گزارش نشست — تغییر سیاست جزوه به Markdown-only
تاریخ: 2027-01-01

## درخواست و تصمیم قطعی
کاربر سیاست قبلی را تغییر داد: از این پس دستیار فقط فایل‌های MD جزوه را ایجاد/تکمیل و در GitHub نگهداری می‌کند. کاربر فایل MD را دانلود و شخصاً در رایانه خود به PDF تبدیل می‌کند. ساخت PDF توسط دستیار و نگهداری PDF در Personal Library از وظایف دستیار حذف می‌شود. این تصمیم باید در Master و Instructions جایگزین کامل بند قبلی شود.

## بررسی مقصد پیش از نوشتن
- مخزن: EngBehroozNabizad/CASIO-Mohasebat
- مالک: EngBehroozNabizad
- شاخه پیش‌فرض: main
- HEAD پیش از تغییر: d917a0cd3c6a1244836f84d062234f7b6cd8bdaf
- مجوزهای مخزن: push=true و admin=true؛ سطح دسترسی collaborator=admin
- Master جاری پیش از تغییر: REV238؛ blob SHA: 4849612cf5149af61446387b73d2041477e66994
- مخزن RASTA استفاده یا تغییر داده نشد.

## فایل‌ها و گردش‌کار مرتبط
- منبع جزوه: docs/EXAM_STUDY_BOOKLET.md؛ محتوای آموزشی آن در این تغییر تغییر نکرد.
- Master قبلی در بخش REV237 الزام ساخت PDF و بارگذاری آن در Personal Library را داشت؛ آن بند با سیاست MD-only جایگزین شد.
- فایل Instructions قبلی REV06 شامل بند متعارض PDF/Library بود؛ نسخه کامل REV07 با کمتر از 8000 کاراکتر جایگزین می‌شود.
- workflow .github/workflows/build-exam-study-booklet.yml با push روی MD، PDF را می‌ساخت، اعتبارسنجی می‌کرد، به مخزن commit و به‌صورت artifact منتشر می‌کرد؛ این workflow باید حذف شود تا PDF خودکار ساخته نشود.

## وضعیت محتوا و آزمون‌ها
- جزوه فعلی دو فصل مربوط به سؤال‌های 58 و 59 مهر 1402 دارد؛ در این تغییر محتوای آموزشی آن‌ها تغییر نکرد.
- مسیر دستی T02 طبق گزارش کاربر Q1، Q2، Q58 و Q59 را پوشش داده است؛ 4/54 تکمیل و سؤال پنجم گام بعدی است.
- این تغییر سیاستی است؛ تست نرم‌افزاری یا ساخت PDF لازم نیست و هیچ اجرای PDF انجام نشده است.

## ثبت و راستی‌آزمایی واقعی GitHub
- Commit نخست، ثبت نسخه‌های جدید و همگام‌سازی اسناد: 122411d0832d1aac7d9d5b8bed82a8c2edfad878.
- Master جدید: docs/MASTER_REFERENCE_CASIO_REV239.md؛ blob SHA: 37bd1a9856959af35054de5dcff810d6d2782a17؛ read-back موفق؛ 1,174,678 نویسه و 14,996 خط.
- کنترل حفظ محتوا: بخش قبل از سیاست و بخش Q59 بعد از سیاست با نسخه قبلی تطبیق ساختاری شد؛ فقط عنوان/وضعیت بالای سند و بخش سیاست موردنظر تغییر کرد و بخش‌های معتبر قبلی حفظ شدند.
- Instructions جدید: docs/PROJECT_INSTRUCTIONS_REV07.md؛ blob SHA: 06a3875be1326f7597c6e0b64649826dafd27ff8؛ read-back موفق؛ 7,658 کاراکتر (کمتر از 8,000).
- README.md، logs/PROJECT_STATUS.md و این گزارش نشست در commit نخست ثبت و بازخوانی شدند.
- Commit دوم 78428cd045b045d4e1e1d28837075112b7949940 Master قدیمی REV238، Instructions قدیمی REV06 و workflow ساخت PDF را حذف کرد؛ fetch مستقیم هر سه مسیر پس از حذف NOT_FOUND برگرداند.

## وضعیت سه‌گانه
- تصمیم: توسط کاربر صریحاً درخواست و تأیید شده است.
- نوشته/ثبت‌شده: REV239 و REV07 در commit 122411d0832d1aac7d9d5b8bed82a8c2edfad878؛ حذف نسخه‌های قدیمی و workflow در commit 78428cd045b045d4e1e1d28837075112b7949940؛ REV240 و اسناد همگام در commit بعدی ثبت شدند.
- اجراشده: fetch مستقیم workflow حذف‌شده، Master REV238 و Instructions REV06 پاسخ NOT_FOUND داد؛ فایل docs/EXAM_STUDY_BOOKLET.pdf نیز موجود نیست (NOT_FOUND).
- مستقلاً اعتبارسنجی‌شده: REV240 با blob SHA e423cc326c00ae9f9aea02f515715b4c1fb020f8، 1,175,952 نویسه و 15,001 خط از GitHub read-back شد؛ REV07 با SHA 06a3875be1326f7597c6e0b64649826dafd27ff8 و 7,658 کاراکتر read-back شد. README و PROJECT_STATUS نیز به REV240 همگام و read-back شدند؛ workflow و نسخه‌های قدیمی حذف‌شده NOT_FOUND شدند.

## گام بعد
ادامه مسیر دستی T02 از سؤال پنجم؛ هر نکته جدید به docs/EXAM_STUDY_BOOKLET.md افزوده و فقط همان Markdown در GitHub نگهداری می‌شود.
