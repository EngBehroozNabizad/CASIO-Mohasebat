# پروژه Casio Mohasebat

مخزن مستقل برای بررسی، انتخاب و آماده‌سازی ماشین‌حساب برنامه‌پذیر جهت آزمون محاسبات نظام مهندسی عمران.

## وضعیت جاری — 2026-12-18 (REV71)
- آخرین Master Reference ثبت‌شده: [MASTER_REFERENCE_CASIO_REV71](docs/MASTER_REFERENCE_CASIO_REV71.md)؛ REV57 آخرین نسخه تأییدشده Project Sources است و کاربر باید REV71 را جایگزین آن کند. برای دانلود موبایلی، Workflow بسته ZIP حاوی MD/TXT/راهنما می‌سازد.
- منبع جدید تحلیل سؤال‌ها: دو RAR پاک‌سازی‌شده موجود در Project Sources که مجموعاً 13 PDF از آزمون‌های مهر 1398 تا آبان 1405 دارند.
- هر دو RAR پاک‌سازی‌شده materialize و 13 PDF از آن‌ها استخراج شد؛ مجموع 1,012 صفحه است. متن دیجیتال هر 13 سند در `docs/extracted/` ثبت و read-back شد؛ مجموع متن‌های قابل جست‌وجو پس از افزودن نشانگر صفحه 2,054,495 بایت است. Manifest شامل SHA-256 فایل‌های PDF و متن‌هاست. 108 صفحه کم‌متن و 37 صفحه بدون لایه متنی برای بازبینی تصویری علامت‌گذاری شده‌اند؛ OCR کامل نشده است.
- فایل‌های متنی، OCR و گزارش‌های استخراج قبلی هشت PDF که از نسخه‌های تبلیغ‌دار تهیه شده بودند از شاخه جاری GitHub حذف شدند. آن داده‌ها مبنای تحلیل جدید نیستند.
- فهرست آرشیو پاک‌سازی‌شده: [13-PDF-CLEAN-INVENTORY.md](docs/question-archive/13-PDF-CLEAN-INVENTORY.md).
- چارچوب خانواده‌ها: [QUESTION_TAXONOMY_DRAFT_0.1.md](docs/question-archive/QUESTION_TAXONOMY_DRAFT_0.1.md). پیش‌نویس تیپ‌های الگوریتمی کاندید: [QUESTION_TAXONOMY_DRAFT_0.8.md](docs/question-archive/QUESTION_TAXONOMY_DRAFT_0.8.md). ماتریس‌ها: [آبان 1405](docs/question-archive/QUESTION_MATRIX_1405_ABAN.md)، [مرداد 1400](docs/question-archive/QUESTION_MATRIX_1400_MORDAD.md)، [دی 1401](docs/question-archive/QUESTION_MATRIX_1401_DEY.md)، [شهریور 1401](docs/question-archive/QUESTION_MATRIX_1401_SHAHRIVAR.md)، [اردیبهشت 1402](docs/question-archive/QUESTION_MATRIX_1402_ORDIBEHESHT.md)، [اسفند 1402](docs/question-archive/QUESTION_MATRIX_1402_ESFAND.md)، [مهر 1402](docs/question-archive/QUESTION_MATRIX_1402_MEHR.md)، [مرداد 1403](docs/question-archive/QUESTION_MATRIX_1403_MORDAD.md)، [آبان 1403](docs/question-archive/QUESTION_MATRIX_1403_ABAN.md)، [خرداد 1404](docs/question-archive/QUESTION_MATRIX_1404_KHORDAD.md)، [دی 1404](docs/question-archive/QUESTION_MATRIX_1404_DEY.md).
- یازده دفترچه دارای متن سؤال از 1400 تا 1405، هرکدام با 60 سؤال، اکنون ماتریس کامل دارند؛ مجموعاً 660 ردیف. 120 واحد پاسخ‌نامه مهر 1398/1399 در دو نمایه اولیه ثبت شده‌اند؛ این نگاشت‌ها هنوز با دفترچه خام به‌طور رسمی جفت نشده و پاسخ‌هایشان مستقل حل/اعتبارسنجی نشده است.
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
- مهر 1398: [نمایه 60 واحد راه‌حل](docs/question-archive/SOLUTION_INDEX_1398_MEHR_DRAFT.md). صفحه‌های 16-17 و 44-45 ادامه یکدیگرند؛ S01-S60 شناسه‌های داخلی‌اند. بازبینی تصویری صفحه 39، افت نیروی پیش‌تنیدگی را نشان داد و S38 به T31 اصلاح شد.
- مهر 1399: [نمایه اولیه 60 واحد راه‌حل](docs/question-archive/SOLUTION_MAPPING_1399_MEHR_DRAFT.md). Q23 صفحه 23 و Q24 صفحه 24 دو سؤال مستقل‌اند؛ Q38 در صفحه‌های 38-39 ادامه دارد، Q39 صفحه 40 است و Q46 در صفحه 47 لنگر صریح دارد.
- گزارش: [نگاشت پاسخ‌نامه‌های 1398 و 1399](logs/2026-12-18-1398-1399-answerkey-mapping.md).

## گزارش فراوانی تیپ‌ها
[QUESTION_TYPE_FREQUENCY_780_DRAFT_0.2.md](docs/question-archive/QUESTION_TYPE_FREQUENCY_780_DRAFT_0.2.md) — شمارش اصلاح‌شده 780 ردیف، شامل 777 تیپ مشخص و 3 تیپ نامشخص؛ 34 شناسه کاندید در ماتریس‌ها مشاهده شده‌اند.

## گام بعدی
ممیزی الگوریتمی مرزهای T22 و T23 و سایر تیپ‌های پرتکرار، بازبینی موارد کم‌اطمینان، سپس حل مستقل نمونه‌های نماینده و اعتبارسنجی روابط با منابع جاری.


## تحلیل فراوانی تیپ‌های الگوریتمی — REV70
- گزارش: [QUESTION_TYPE_FREQUENCY_780_DRAFT_0.2.md](docs/question-archive/QUESTION_TYPE_FREQUENCY_780_DRAFT_0.2.md). ماتریس آبان 1405 نیز اکنون ستون تیپ الگوریتمی کاندید دارد؛ 57 از 60 سؤال تیپ‌گذاری شده‌اند.
- از 780 ردیف 13 سند، 777 ردیف تیپ کاندید دارند و 3 سؤال آبان 1405 (5، 11، 34) تیپ نامشخص‌اند. خانواده اصلی برای 778 ردیف مشخص و برای 2 سؤال نامشخص است.
- taxonomy نسخه 0.8 دارای 34 شناسه کاندید است. در بازبینی مرزها، الگوریتم‌های برش یک‌طرفه، پیچش، پانچ/برش دوطرفه و برش‌اصطکاکی از هم جدا شدند؛ T32، T33 و T34 شناسه‌های مستقل‌اند و این تفکیک سؤال جدیدی به آرشیو اضافه نکرد.
- فراوانی مهم‌ترین تیپ‌ها: T22=73، T23=62، T17=57، T24=56، T02=54، T08=46، T09=43، T19=41، T18=40. همچنین T32=14، T33=12 و T34=2. این‌ها شمارش انتساب‌های اولیه‌اند و تعداد برنامه‌های نهایی را تعیین نمی‌کنند.
- گام بعدی: ممیزی الگوریتمی T23 و T22، بازبینی موارد کم‌اطمینان، سپس حل مستقل نمونه‌های پرتکرار.


## تصحیح نهایی و Master Reference جاری — REV71
- گزارش فراوانی اولیه 0.1 حذف شده و تنها گزارش جاری [QUESTION_TYPE_FREQUENCY_780_DRAFT_0.2.md](docs/question-archive/QUESTION_TYPE_FREQUENCY_780_DRAFT_0.2.md) است.
- Master Reference کامل: [MASTER_REFERENCE_CASIO_REV71.md](docs/MASTER_REFERENCE_CASIO_REV71.md). REV57 آخرین نسخه تأییدشده Project Sources است تا کاربر REV71 را جایگزین کند.
- شمارش کنترل‌شده: 780 ردیف، 777 تیپ مشخص، 3 تیپ نامشخص، 778 خانواده مشخص، 2 خانواده نامشخص، 34 شناسه کاندید.
