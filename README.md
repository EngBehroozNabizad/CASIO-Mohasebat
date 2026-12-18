# پروژه Casio Mohasebat

مخزن مستقل برای بررسی، انتخاب و آماده‌سازی ماشین‌حساب برنامه‌پذیر جهت آزمون محاسبات نظام مهندسی عمران.

## وضعیت جاری — 2026-12-18 (REV68)
- آخرین Master Reference ثبت‌شده: [MASTER_REFERENCE_CASIO_REV68](docs/MASTER_REFERENCE_CASIO_REV68.md)؛ REV57 آخرین نسخه تأییدشده Project Sources است و کاربر باید REV68 را جایگزین آن کند. برای دانلود موبایلی، Workflow بسته ZIP حاوی MD/TXT/راهنما می‌سازد.
- منبع جدید تحلیل سؤال‌ها: دو RAR پاک‌سازی‌شده موجود در Project Sources که مجموعاً 13 PDF از آزمون‌های مهر 1398 تا آبان 1405 دارند.
- هر دو RAR پاک‌سازی‌شده materialize و 13 PDF از آن‌ها استخراج شد؛ مجموع 1,012 صفحه است. متن دیجیتال هر 13 سند در `docs/extracted/` ثبت و read-back شد؛ مجموع متن‌های قابل جست‌وجو پس از افزودن نشانگر صفحه 2,054,495 بایت است. Manifest شامل SHA-256 فایل‌های PDF و متن‌هاست. 108 صفحه کم‌متن و 37 صفحه بدون لایه متنی برای بازبینی تصویری علامت‌گذاری شده‌اند؛ OCR کامل نشده است.
- فایل‌های متنی، OCR و گزارش‌های استخراج قبلی هشت PDF که از نسخه‌های تبلیغ‌دار تهیه شده بودند از شاخه جاری GitHub حذف شدند. آن داده‌ها مبنای تحلیل جدید نیستند.
- فهرست آرشیو پاک‌سازی‌شده: [13-PDF-CLEAN-INVENTORY.md](docs/question-archive/13-PDF-CLEAN-INVENTORY.md).
- چارچوب خانواده‌ها: [QUESTION_TAXONOMY_DRAFT_0.1.md](docs/question-archive/QUESTION_TAXONOMY_DRAFT_0.1.md). پیش‌نویس تیپ‌های الگوریتمی کاندید: [QUESTION_TAXONOMY_DRAFT_0.6.md](docs/question-archive/QUESTION_TAXONOMY_DRAFT_0.6.md). ماتریس‌ها: [آبان 1405](docs/question-archive/QUESTION_MATRIX_1405_ABAN.md)، [مرداد 1400](docs/question-archive/QUESTION_MATRIX_1400_MORDAD.md)، [دی 1401](docs/question-archive/QUESTION_MATRIX_1401_DEY.md)، [شهریور 1401](docs/question-archive/QUESTION_MATRIX_1401_SHAHRIVAR.md)، [اردیبهشت 1402](docs/question-archive/QUESTION_MATRIX_1402_ORDIBEHESHT.md)، [اسفند 1402](docs/question-archive/QUESTION_MATRIX_1402_ESFAND.md)، [مهر 1402](docs/question-archive/QUESTION_MATRIX_1402_MEHR.md)، [مرداد 1403](docs/question-archive/QUESTION_MATRIX_1403_MORDAD.md)، [آبان 1403](docs/question-archive/QUESTION_MATRIX_1403_ABAN.md)، [خرداد 1404](docs/question-archive/QUESTION_MATRIX_1404_KHORDAD.md)، [دی 1404](docs/question-archive/QUESTION_MATRIX_1404_DEY.md).
- یازده دفترچه دارای متن سؤال از 1400 تا 1405، هرکدام با 60 سؤال، اکنون ماتریس کامل دارند؛ مجموعاً 660 ردیف. 120 سؤال/راه‌حل دو پاسخ‌نامه 1398 مهر و 1399 مهر هنوز به نگاشت دستی نیاز دارند و جدا از 660 سؤال دفترچه‌ها ردیابی می‌شوند.
- دسته سوم جدیدی جدا از این مجموعه آغاز نشود؛ تمام 13 PDF فعلی یکجا مبنای تحلیل هستند.

## اصول پروژه
1. پاسخ‌ها و مستندات فارسی؛ نام فایل‌ها و سورس‌ها ASCII.
2. نوشته‌شدن، اجرای واقعی و اعتبارسنجی مستقل جدا ثبت شوند.
3. هیچ بند، ضریب یا رابطه مهندسی بدون منبع معتبر وارد برنامه نشود.
4. معماری ماژولار: فایل‌های اجرایی تیپ‌محور مستقل و الگوریتم‌های مشترک در ماژول‌های مشترک؛ منوی مرکزی فعلاً کنار گذاشته شده است.
5. مخزن EngBehroozNabizad/RASTA متعلق به پروژه دیگری است و مقصد این پروژه نیست.

## ساختار
- docs/: مرجع پروژه و اسناد فنی/منابع
- docs/question-archive/: فهرست 13 PDF و نتایج تیپ‌بندی
- decisions/: تصمیم‌های ثبت‌شده
- logs/: گزارش جلسات و وضعیت جاری
- src/: سورس برنامه‌ها
- tests/: تست‌ها و داده‌های آزمون
- test-reports/: گزارش اجرا و اعتبارسنجی

گزارش بازاستخراج و کنترل کیفیت: [EXTRACTION_QA_AND_INDEXING_2026-12-18.md](logs/2026-12-18-clean-archive-extraction-and-cross-exam-progress.md). فهرست متن‌های ثبت‌شده و checksumها: [EXTRACTED_TEXT_MANIFEST_2026-12-18.md](docs/question-archive/EXTRACTED_TEXT_MANIFEST_2026-12-18.md).

## تحویل موبایلی Master Reference
Workflow دائمی `.github/workflows/package-master-reference.yml` با هر ثبت Master Reference جدید، بسته ZIP موبایلی (فایل MD اصلی، نسخه TXT و راهنمای START_HERE) را به‌عنوان Artifact می‌سازد.

## نمایه پاسخ‌نامه‌های قدیمی
- مهر 1398: [نمایه 60 واحد راه‌حل](docs/question-archive/SOLUTION_INDEX_1398_MEHR_DRAFT.md). صفحه‌های 16-17 و 44-45 ادامه یکدیگرند؛ شناسه‌های S01-S60 داخلی‌اند و با دفترچه خام تطبیق رسمی نشده‌اند.
- مهر 1399: [نگاشت اولیه 60 سؤال/واحد راه‌حل](docs/question-archive/SOLUTION_MAPPING_1399_MEHR_DRAFT.md). صفحه‌های 23-24 یک مسئله پیوسته‌اند و صفحه 47 دارای لنگر صریح سؤال 46 است؛ برخی صفحات متن تشریحی کافی ندارند.
- گزارش: [نگاشت پاسخ‌نامه‌های 1398 و 1399](logs/2026-12-18-1398-1399-answerkey-mapping.md).

## گام بعدی
مقایسه بین‌آزمونی فراوانی/مرز تیپ‌های T01-T30 از روی 780 انتساب اولیه، بازبینی تصویری موارد کم‌اطمینان، و سپس حل مستقل نمونه‌های تیپ‌های پرتکرار و اعتبارسنجی روابط با منابع جاری.
