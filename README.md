# وضعیت جاری پروژه Casio Mohasebat
آخرین به‌روزرسانی: 2027-01-01 — Master REV250 / جزوه خودبسنده

## وضعیت جاری
- مرجع جاری Master پس از راستی‌آزمایی این checkpoint، REV241 است؛ تنها در GitHub نگهداری می‌شود.
- جزوه جاری فقط docs/EXAM_STUDY_BOOKLET.md است؛ فایل Markdown با 16,957 نویسه ثبت و از GitHub بازخوانی شده است.
- استاندارد خودبسندگی مثال‌ها به جزوه افزوده شد: متن کامل سؤال، توصیف شکل، تمام ابعاد، تکیه‌گاه‌ها و releaseها، داده‌های مصالح/مقاطع، بارها و واحدها، مجهولات، قرارداد علامت، منشأ داده‌ها، نرمال‌سازی و محدودیت مدل باید صریح باشند.
- Q58 و Q59 مهر 1402 از روی PDF اصلی، صفحات 31 و 32، بازبینی تصویری و بازنویسی شدند. برای Q59 محدودیت مدل کاهش‌یافته پاسخنامه نیز آشکارا ثبت شده است.
- مسیر دستی T02 طبق گزارش کاربر تا چهار سؤال (Q1، Q2، Q58 و Q59 مهر 1402) پیش رفته است؛ نقطه ادامه سؤال پنجم از 54 سؤال است.
- کاربر فایل MD را دانلود و شخصاً با Pandoc/XeLaTeX به PDF تبدیل می‌کند؛ دستیار PDF نمی‌سازد و workflow خودکار PDF وجود ندارد.
- Host Regression #9 با 325/325 روی CPython 3.13.18 و T02CHECK با 3/3 در شبیه‌ساز Windows FX-CG50 گزارش شده‌اند؛ این نتایج معادل تست سخت‌افزار فیزیکی نیستند.
- مخزن رسمی: EngBehroozNabizad/CASIO-Mohasebat؛ مالک EngBehroozNabizad؛ شاخه main. مخزن RASTA خارج از محدوده است.

## فایل‌های T02 برای آزمایش در شبیه‌ساز FX-CG50

- [T02CORE.py — موتور اصلی](calculator/fx_cg50/T02CORE.py)
- [T02CHECK.py — سه مدل smoke test](calculator/fx_cg50/T02CHECK.py)
- [T02COMPAT.py — 17 آزمون builtinهای محیط](calculator/fx_cg50/T02COMPAT.py)
- [T02ADV.py — شش آزمون مسیرهای پیشرفته T02](calculator/fx_cg50/T02ADV.py)
- [T02RUN.py — Runner شبیه‌ساز](calculator/fx_cg50/T02RUN.py)
- [گزارش اجرای شبیه‌ساز 26/26](test-reports/T02_EMULATOR_RUN_2026-12-31.md)
- [T02UI.py — رابط ورود دستی MVP](calculator/fx_cg50/T02UI.py)
- [راهنمای ورود دستی T02](docs/T02_MANUAL_INPUT_GUIDE.md)
- [راهنمای انتقال و آزمون](docs/T02_FXCG50_PORT.md)
- [گزارش اجرای T02CHECK توسط کاربر](test-reports/T02_FXCG50_DEVICE_SMOKE_2026-12-27.md)
- [گزارش ساخت و آزمون میزبان T02COMPAT](test-reports/T02_FXCG50_COMPAT_PROBE_2026-12-27.md)
- [گزارش CI بسته T02ADV — 150 تست میزبان و 6/6 PASS](test-reports/T02_FXCG50_ADVANCED_HOST_2026-12-27.md)
- [GitHub Actions Run #40 — T02ADV](https://github.com/EngBehroozNabizad/CASIO-Mohasebat/actions/runs/52143652027)
- داده‌های استخراج‌شده: [Batch 01](docs/question-archive/T02_BATCH_01_EXTRACTED.json)، [Batch 02](docs/question-archive/T02_BATCH_02_EXTRACTED.json)، [Batch 03](docs/question-archive/T02_BATCH_03_EXTRACTED.json)، [Batch 04](docs/question-archive/T02_BATCH_04_EXTRACTED.json)، [Batch 05](docs/question-archive/T02_BATCH_05_EXTRACTED.json). گزارش‌های دسته‌ها: [02](test-reports/T02_BATCH_02_EXTRACTION_2026-12-28.md)، [03](test-reports/T02_BATCH_03_EXTRACTION_2026-12-28.md)، [04](test-reports/T02_BATCH_04_EXTRACTION_2026-12-28.md)، [05](test-reports/T02_BATCH_05_EXTRACTION_2026-12-28.md).
- CI میزبان #72: 226 تست OK؛ T02CHECK=3/3، T02ADV=6/6، T02EDGE=7/7، T02BENCH=5/5، T02STRESS=4/4 و py_compile موفق. این نتایج جای اجرای شبیه‌ساز Windows یا سخت‌افزار را نمی‌گیرند.
- [گزارش ممیزی بازانتساب T02](docs/question-archive/T02_TYPE_RECLASSIFICATION_2026-12-28.md) و [گزارش رگرسیون سؤال‌های تاریخی T02](test-reports/T02_HISTORICAL_SOLVER_REGRESSIONS_2026-12-28.md).
- [CI Run #72 — 226 تست میزبان](https://github.com/EngBehroozNabizad/CASIO-Mohasebat/actions/runs/52178284445).
- [تصمیم توقف ClassPad و انتخاب انحصاری FX-CG50 — DEC-0013](decisions/DEC-0013-fx-cg50-primary-classpad-suspended.md)
- [گزارش رفع خطای enumerate](test-reports/T02_FXCG50_ENUMERATE_COMPATIBILITY_FIX_2026-12-25.md)
- [GitHub Actions Run 51787010463 — 146 تست میزبان](https://github.com/EngBehroozNabizad/CASIO-Mohasebat/actions/runs/51787010463)

## وضعیت T02
- نمایه رسمی F01/T02 دارای 55 ردیف است؛ 54 مورد دوبعدی و یک مورد Grillage سه‌بعدی خارج از حل‌گر فعلی.
- مسیر دستی T02UI: سؤال 1 و دو قاب سؤال 2 از آزمون مهر 1402 طبق گزارش کاربر در emulator حل شده‌اند؛ خروجی خام عددی emulator موجود نیست.
- N با قید دقیق محوری و rank-check در هر دو هسته اجرا می‌شود؛ اعضای دارای force recovery غیر یکتا در خروجی علامت می‌خورند و UI هشدار می‌دهد.
- رگرسیون Q1/Q2 با N دقیق موفق است؛ بارهای محوری uniform/point/linear با N نیز تست شده‌اند.
- N با گرادیان دمایی و mean ΔT صفر، فنر انتقالی قائم و عضو خرپایی سری تست شده است. گرمایش یکنواخت با mean ΔT غیرصفر برای قاب N صریحاً رد می‌شود.
- Host Regression #9 / 53043069104: 325/325 تست و تمام probeها و py_compile موفق روی commit 42704efa8cc429660cc8cf04832b9b43b9d8ffa8.
- تست‌های near-dependent در host موفق شدند؛ benchmark FX-CG50 و اجرای جدید T02UI/T02CHECK در emulator هنوز انجام نشده؛ سخت‌افزار فیزیکی نیز آزمایش نشده است.
- گزارش فنی: `test-reports/T02_AXIAL_INEXTENSIBILITY_MPC_2026-12-31.md`؛ log: `logs/2026-12-31-t02-emulator-questions-01-02.md`.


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

## گزارش فراوانی و Taxonomy جاری

- تعریف تیپ‌ها: [QUESTION_TAXONOMY_DRAFT_0.32.md](docs/question-archive/QUESTION_TAXONOMY_DRAFT_0.32.md).
- مبنای شمارش تاریخی: [QUESTION_TYPE_FREQUENCY_780_DRAFT_0.25.md](docs/question-archive/QUESTION_TYPE_FREQUENCY_780_DRAFT_0.25.md).
- جدول همگام‌شده با 20 حذف جاری، 760 واحد فعال و اولویت برنامه‌نویسی در بخش 182-5 از Master REV154 است. گزارش 0.25 به‌تنهایی وضعیت حذف‌های نهایی REV154 را نشان نمی‌دهد؛ برای شمار فعال جاری از جدول Master استفاده شود.

## گام بعدی

1. دریافت باینری PDF ویرایش دوم از لینک رسمی بالا، کنترل صفحه عنوان/ابلاغیه/اصلاحیه‌ها و بازبینی بندها و جداول؛ تا آن زمان تیپ‌های وابسته SOURCE_BLOCKED می‌مانند.
2. آغاز طراحی تیپ‌به‌تیپ از اولویت P1، پس از تثبیت ورودی/خروجی و بند/صفحه/جدول مرجع برای هر زیرشاخه.
3. بازبینی تصویری صفحات مرتبط مباحث 6، 7 و 8 و کنترل دقیق منابع برای هر تیپ پیش از کدنویسی.
4. هنگام انتشار، فهرست رسمی مواد آزمون نوبت بعد در inbr.ir دوباره کنترل شود.

## تحلیل فراوانی تیپ‌های الگوریتمی — REV70
- گزارش: [QUESTION_TYPE_FREQUENCY_780_DRAFT_0.4.md](docs/question-archive/QUESTION_TYPE_FREQUENCY_780_DRAFT_0.4.md). ماتریس آبان 1405 نیز اکنون ستون تیپ الگوریتمی کاندید دارد؛ 57 از 60 سؤال تیپ‌گذاری شده‌اند.
- از 780 ردیف 13 سند، 777 ردیف تیپ کاندید دارند و 3 سؤال آبان 1405 (5، 11، 34) تیپ نامشخص‌اند. خانواده اصلی برای 778 ردیف مشخص و برای 2 سؤال نامشخص است.
- taxonomy نسخه 0.8 دارای 34 شناسه کاندید است. در بازبینی مرزها، الگوریتم‌های برش یک‌طرفه، پیچش، پانچ/برش دوطرفه و برش‌اصطکاکی از هم جدا شدند؛ T32، T33 و T34 شناسه‌های مستقل‌اند و این تفکیک سؤال جدیدی به آرشیو اضافه نکرد.
- فراوانی مهم‌ترین تیپ‌ها: T22=73، T23=62، T17=57، T24=56، T02=54، T08=46، T09=43، T19=41، T18=40. همچنین T32=14، T33=12 و T34=2. این‌ها شمارش انتساب‌های اولیه‌اند و تعداد برنامه‌های نهایی را تعیین نمی‌کنند.
- گام بعدی: ممیزی الگوریتمی T23 و T22، بازبینی موارد کم‌اطمینان، سپس حل مستقل نمونه‌های پرتکرار.


## تصحیح نهایی و Master Reference جاری — REV71
- گزارش فراوانی اولیه 0.1 حذف شده و تنها گزارش جاری [QUESTION_TYPE_FREQUENCY_780_DRAFT_0.4.md](docs/question-archive/QUESTION_TYPE_FREQUENCY_780_DRAFT_0.4.md) است.
- Master Reference کامل: [MASTER_REFERENCE_CASIO_REV97.md](docs/MASTER_REFERENCE_CASIO_REV97.md)؛ Blob SHA: `b041ee1368093b7c16bbbc428ece80ef941dd86f`؛ Commit اصلاح نهایی: `cde2bff77c7611deff371b2cb9bc9e525b8393dc`.
- شمارش کنترل‌شده: 780 ردیف، 777 تیپ مشخص، 3 تیپ نامشخص، 778 خانواده مشخص، 2 خانواده نامشخص، 34 شناسه کاندید.


## ممیزی تیپ‌های اتصال فولادی — REV72
- T23 که قبلاً 62 مورد داشت، تفکیک شد: T35 اتصالات پیچی=21، T36 جوش=11، T37 حالت‌های حدی موضعی=7، T38 مهار/انکر به بتن=5؛ T23 برای 5 اتصال ترکیبی/چندمسیره باقی ماند.
- دو مورد اتصال لرزه‌ای ویژه به T24 منتقل شد؛ 11 ردیف نامرتبط یا فاقد متن کافی از T23 خارج شدند و بدون تیپ باقی ماندند.
- در کل آرشیو 780 واحد، 766 ردیف تیپ کاندید و 14 ردیف بدون تیپ وجود دارد؛ 778 خانواده اصلی مشخص و 2 خانواده نامشخص‌اند.
- taxonomy نسخه 0.9 شامل 38 شناسه کاندید و گزارش فراوانی جاری [QUESTION_TYPE_FREQUENCY_780_DRAFT_0.4.md](docs/question-archive/QUESTION_TYPE_FREQUENCY_780_DRAFT_0.4.md) است.


## ممیزی T22 و بازشماری نهایی آرشیو — REV73
- 13 سند مبدأ (11 ماتریس و دو نمایه پاسخ‌نامه) پس از اصلاح ستون‌بندی از نو خوانده و شمارش شدند.
- T22 قبلی 73 مورد داشت؛ 69 مورد به زیرتیپ‌های اعضای کششی/فشاری/خمشی/برش جان/اندرکنش و ستون مختلط منتقل شدند: T39=4، T40=15، T41=34، T42=8، T43=5، T44=3؛ T22 عمومی فقط 4 مورد مبهم دارد.
- T25 مخصوص تیر مختلط/برشگیر باقی می‌ماند؛ سه ستون مختلط به T44 منتقل شدند.
- پس از اصلاح، 780 ردیف وجود دارد: 766 دارای تیپ کاندید و 14 بدون تیپ؛ 778 خانواده اصلی مشخص و 2 نامشخص؛ اطمینان بالا=558، متوسط=198، پایین=24.
- taxonomy جاری [QUESTION_TAXONOMY_DRAFT_0.12.md](docs/question-archive/QUESTION_TAXONOMY_DRAFT_0.12.md) و گزارش فراوانی [QUESTION_TYPE_FREQUENCY_780_DRAFT_0.4.md](docs/question-archive/QUESTION_TYPE_FREQUENCY_780_DRAFT_0.4.md) است.
- خطای ستون‌بندی در ماتریس‌های چندستونی شناسایی شد؛ 13 فایل از snapshot سالم پیش از T22 بازیابی و اصلاحات T22/T44 با header واقعی تیپ دوباره اعمال شدند. بازخوانی همه 13 فایل، کدهای خانواده را تأیید کرد.


## وضعیت پس از ممیزی کامل دی 1404 — REV76
- مرجع کامل جدید: docs/MASTER_REFERENCE_CASIO_REV76.md؛ Project Sources تا تأیید جایگزینی کاربر همچنان REV75 است.
- ماتریس دی 1404 از روی PDF اصلی در هر 60 سؤال بازسازی شده است.
- چهار مورد قبلاً بدون تیپ: S25/S27 مهر 1398 و Q50/Q51 دی 1404 به T56/T57/T54/T55 تخصیص یافته‌اند.
- Q24 دی 1404 به T56 و Q55 به T39 منتقل شدند.
- گزارش فراوانی 0.7: 780 واحد تیپ کاندید، 56 تیپ فعال، T24 بازنشسته؛ شمارش کلی بر پایه گزارش 0.6 است و 12 سند دیگر در این دور ممیزی محتوایی کامل نشده‌اند.
- هیچ حل مستقل یا اعتبارسنجی آیین‌نامه‌ای برای 780 واحد ادعا نمی‌شود؛ T54 تا T57 هنوز کدنویسی یا اجرا نشده‌اند.


## اسناد اصلی ممیزی REV76
- [MASTER_REFERENCE_CASIO_REV76.md](docs/MASTER_REFERENCE_CASIO_REV76.md)
- [ماتریس بازسازی‌شده دی 1404](docs/question-archive/QUESTION_MATRIX_1404_DEY.md)
- [گزارش ممیزی کامل دی 1404](docs/question-archive/DEY1404_FULL_AUDIT_0.1.md)
- [Taxonomy نسخه 0.15](docs/question-archive/QUESTION_TAXONOMY_DRAFT_0.15.md)
- [گزارش فراوانی نسخه 0.7](docs/question-archive/QUESTION_TYPE_FREQUENCY_780_DRAFT_0.7.md)

Master REV76 با Blob SHA زیر در مخزن بازخوانی شده است:
f59a947c11fd04f8c4d36ed0f856fa06fd3264d5


Master REV78 با Blob SHA `02318adb26c8dffbd3cb0d0755ade2986532b990` ثبت شد؛ گزارش ممیزی هدفمند 0.4 با Blob SHA `de173b44a276e22ad64e95fd156d450d3700abac` بازخوانی شده است.


## ممیزی تکمیلی REV89 — 2026-12-19
- اصلاح ناسازگاری خلاصه اطمینان در دو نمایه پاسخ‌نامه 1398 و 1399؛ هرکدام 60 ردیف با برچسب اطمینان موضوع/الگوریتم بالا، و خلاصه‌های انتهایی همسو شدند.
- گزارش ممیزی هدفمند 0.10 به‌روز شد: پنج مورد EXCLUSION_UNVERIFIED شامل آبان 1405 Q43 نیز فهرست شدند.
- هفت ماتریس قدیمی از متن‌های مرحله‌ای منسوخ درباره «سؤال‌های هنوز ماتریس‌بندی‌نشده» پاکسازی شدند؛ هر 13 سند اکنون وضعیت تکمیل ماتریس‌بندی 780 واحد را از ممیزی معنایی/تصویری جدا می‌کنند.
- وضعیت واقعی: 780 واحد در 13 سند ساختاربندی شده‌اند؛ 16 سؤال رسمی حذف قطعی؛ 764 واحد فعال برای فراوانی؛ پنج مورد حذف نامشخص همچنان فعال. ممیزی محتوایی/تصویری کامل نشده و صفر ایراد هنوز قابل اعلام نیست.
- هیچ آیین‌نامه یا برنامه‌ای در این مرحله دریافت/نوشته/اجرا/اعتبارسنجی نشده است.
- آخرین نسخه Master در GitHub پیش از تکمیل فایل جدید: REV88. فایل REV89 برای تحویل کامل هنوز ساخته نشده؛ Project Sources تا تأیید جایگزینی کاربر REV86 است.

## وضعیت جاری ممیزی — REV90 (2026-12-19)
- [MASTER_REFERENCE_CASIO_REV90.md](docs/MASTER_REFERENCE_CASIO_REV90.md) — نسخه کامل جاری GitHub؛ REV89 در Project Sources توسط کاربر تأیید شده و REV90 هنوز برای جایگزینی دستی تحویل می‌شود.
- [گزارش ممیزی هدفمند 0.11](docs/question-archive/TARGETED_SOURCE_AUDIT_0.11.md) — ممیزی متنی ده سؤال علامت‌گذاری‌شده آبان 1405؛ هر ده تیپ موجود تأیید شد، اما بازبینی تصویری شکل‌ها و داده‌های وابسته همچنان لازم است.
- وضعیت آرشیو: 780 واحد ساختاربندی‌شده، 16 حذف رسمی، 764 واحد فعال، 5 مورد حذف نامشخص؛ ممیزی معنایی/تصویری همه واحدهای فعال هنوز تکمیل نشده است.

## ادامه ممیزی — دسته دوم REV90
چهار سؤال فعالِ دارای ابهام منبعی (دی 1401 Q40، اردیبهشت 1402 Q35، مرداد 1403 Q30 و Q41) از نظر متن/الگوریتم بازبینی شدند؛ هر چهار تیپ موجود تأیید شد و هیچ ردیفی تغییر نکرد. ابهام‌های صورت سؤال رفع نشده و هر پنج مورد حذف نامشخص همچنان فعال‌اند. جزئیات در [گزارش ممیزی 0.11](docs/question-archive/TARGETED_SOURCE_AUDIT_0.11.md) بخش 26 و [Master REV90](docs/MASTER_REFERENCE_CASIO_REV90.md) بخش 29 است.

## تصحیح مرز تیپ‌های ارتعاش باد — REV90
گزارش Crosscheck جانبی با وضعیت جاری همسو شد: 1402 اسفند Q15 در T59 (کنترل پاسخ عرضی باد) و 1403 مرداد Q18 در T30 (ریزش گردابه/عدد استروهال) قرار دارد؛ فراوانی هرکدام یک است. جزئیات در [گزارش ممیزی 0.11](docs/question-archive/TARGETED_SOURCE_AUDIT_0.11.md)، بخش 27.

## تکمیل بازبینی تصویری آبان 1405 — REV90
ده سؤال Q5/Q11/Q16/Q17/Q18/Q20/Q25/Q30/Q34/Q55 از PDF اصلی باز و با متن استخراج‌شده و مسیر حل تطبیق داده شدند؛ هر ده انتساب تیپ تأیید شد و خطای تصویری مؤثر بر استخراج/طبقه‌بندی مشاهده نشد. جزئیات در [گزارش ممیزی 0.11](docs/question-archive/TARGETED_SOURCE_AUDIT_0.11.md)، بخش 25 و [Master REV90](docs/MASTER_REFERENCE_CASIO_REV90.md)، بخش 32.

## تکمیل بازبینی تصویری موارد ابهام‌دار — REV90
چهار مورد دی 1401 Q40، اردیبهشت 1402 Q35، مرداد 1403 Q30 و Q41 از PDF اصلی بازبینی شدند؛ تصاویر ابهام‌های ثبت‌شده را تأیید کرد و تیپ‌ها تغییر نکردند. هر چهار مورد همچنان فعال و EXCLUSION_UNVERIFIED هستند، زیرا مدرک رسمی حذف از نمره نهایی وجود ندارد. جزئیات در [گزارش ممیزی 0.11](docs/question-archive/TARGETED_SOURCE_AUDIT_0.11.md)، بخش 26 و [Master REV90](docs/MASTER_REFERENCE_CASIO_REV90.md)، بخش 33.

## وضعیت OCR صفحات کم‌متن — REV90
هر دو RAR به 13 PDF استخراج و هش/تعداد صفحات با Manifest تطبیق داده شد. 108 صفحه کم‌متن شناسایی شد؛ تلاش دوم OCR پس از 300 ثانیه timeout شد و خروجی‌های ناقص آن تأیید نشده‌اند. هیچ اصلاحی بر مبنای OCR انجام نشده است. جزئیات در [گزارش ممیزی 0.11](docs/question-archive/TARGETED_SOURCE_AUDIT_0.11.md)، بخش 28 و [Master REV90](docs/MASTER_REFERENCE_CASIO_REV90.md)، بخش 35.


## بازبینی تصویری شهریور 1401 Q55 — REV91
سؤال 55 شهریور 1401 از PDF اصلی، صفحه 80، بازبینی شد. انتساب F04/T25 صحیح است؛ عرض مؤثر 1100mm و ابعاد 125mm در شکل دیده می‌شود، اما عرض تیرچه‌ها صریح نیست و پاسخ‌نامه فرض تقریبی نصف عرض مؤثر کل را ذکر می‌کند. سؤال فعال باقی می‌ماند و ابهام منبعی ثبت شده است. جزئیات در [گزارش ممیزی 0.11](docs/question-archive/TARGETED_SOURCE_AUDIT_0.11.md)، بخش 29 و [Master REV91](docs/MASTER_REFERENCE_CASIO_REV91.md)، بخش 36.


## بازبینی تصویری دسته دوم شهریور 1401 — REV92
ده سؤال Q1/Q4/Q6/Q12/Q14/Q30/Q39/Q41/Q44/Q53 از PDF اصلی بازبینی شدند؛ تیپ‌های F04/T21، F01/T02، F02/T05، F04/T39، F06/T19، F06/T18، F06/T34، F06/T61 و F01/T03 مطابق شکل و مسیر حل تأیید شدند. خطای استخراج/تیپ‌بندی پیدا نشد. Q32 و Q50 از ردیف‌های دارای نکته بازبینی این ماتریس هنوز باز هستند. جزئیات در گزارش ممیزی 0.11 بخش 30 و Master REV93 بخش 39.


## سابقه مرجع — REV92
[MASTER_REFERENCE_CASIO_REV93.md](docs/MASTER_REFERENCE_CASIO_REV93.md) نسخه کامل مرجع جاری در GitHub است. این نسخه شامل بازبینی تصویری Q55 و ده سؤال دیگر از آزمون شهریور 1401 است. جایگزینی در Project Sources فقط پس از اقدام و تأیید کاربر انجام‌شده محسوب می‌شود.


## تکمیل بازبینی تصویری شهریور 1401 — REV93
Q32 (صفحه 41، F06/T32) و Q50 (صفحه 71، F05/T49) نیز بازبینی شدند و انتساب هر دو صحیح بود. بدین ترتیب تمام 13 ردیف علامت‌گذاری‌شده این ماتریس از نظر تصویر/تیپ بررسی شدند. جزئیات در گزارش ممیزی 0.16 بخش‌های 35 و 36 و Master REV98 بخش‌های 54 تا 58.


## سابقه مرجع — REV102 (تاریخی)
[MASTER_REFERENCE_CASIO_REV99.md](docs/MASTER_REFERENCE_CASIO_REV99.md) نسخه کامل مرجع جاری در GitHub است. در این بازنگری، 180 سؤال از سه دفترچه دی 1402، آبان 1403 و دی 1404 با متن پاسخ‌نامه تطبیق شدند؛ خطای قابل اثباتی در دسته‌های تکمیل‌شده مشاهده نشد؛ تطبیق کامل اردیبهشت 1402 و شهریور 1401 هنوز باز است. کاربر REV99 را در Project Sources جایگزین و تأیید کرده است؛ REV102 هنوز نیازمند جایگزینی و تأیید کاربر است.


## اصلاح رسمی وضعیت حذف — REV123
- Q35 اردیبهشت 1402، Q30 و Q41 مرداد 1403 در راهنماهای رسمی inbr.ir پاسخ گزینه‌دار دارند و فعال‌اند.
- Q43 آبان 1405 در کلید رسمی مستقیم inbr.ir حذف است.
- آمار جاری: 18 حذف، 642 سؤال رسمی فعال و 762 واحد فعال با احتساب 120 واحد راه‌حل تاریخی.


## تکمیل مدرک Q35 — REV126
- کلید رسمی مستقیم اردیبهشت 1402 دفترچه A در inbr.ir، صفحه 24 PDF، Q35=1 را ثبت می‌کند.
- راهنمای تشریحی رسمی همان آزمون نیز گزینه 1 و دو مقدار Vc حدود 71.856 و 75.600 kN را درج می‌کند.
- نسخه آرشیوی پروژه برای Q35 گزینه 2 و 76.17 kN گزارش کرده است؛ تطبیق ترتیب گزینه‌ها/نسخه دفترچه هنوز باز است و نباید دو شماره گزینه را یکی فرض کرد.


## بازبینی تازه آرشیو — 2026-12-20 / REV126
- دو RAR تازه‌بارگذاری‌شده استخراج شدند؛ 13 PDF، 1,012 صفحه. متن استخراج‌شده و تعداد صفحات هر 13 فایل با snapshot قبلی یکسان است؛ SHA-256 باینری 7 فایل یکسان و 6 فایل متفاوت است.
- صفحه 53 سؤال Q35 اردیبهشت 1402 در دو snapshot از نظر پیکسلی یکسان است. اختلاف گزینه رسمی و گزینه‌بندی آرشیو همچنان حل‌نشده؛ Q35 طبق کلید رسمی فعال است.
- جزئیات: docs/question-archive/TARGETED_SOURCE_AUDIT_0.48.md و docs/MASTER_REFERENCE_CASIO_REV126.md.


## سرنخ جدید Q35 — ویرایش سوم پاسخنامه سبزسازه
- کانال عمومی سبزسازه فایل پاسخنامه محاسبات اردیبهشت 1402 کد 303A، ویرایش سوم را معرفی کرده و اعلام کرده پاسخ Q35 به‌روزرسانی شده است.
- فایل PDF ویرایش سوم هنوز دریافت و بازخوانی نشده؛ بنابراین محتوای اصلاح تأیید نشده و وضعیت رسمی Q35 تغییر نمی‌کند.
- گزارش ممیزی جاری: `docs/question-archive/TARGETED_SOURCE_AUDIT_0.48.md`.


## پیشرفت REV187 — T02EDGE و بازیابی بانک سؤال‌ها
- [T02BENCH.py — benchmark اولیه 5/5؛ زمان‌سنج و API حافظه unavailable](calculator/fx_cg50/T02BENCH.py)
- [گزارش اجرای T02BENCH در محیط Python ماشین‌حساب](test-reports/T02_FXCG50_BENCHMARK_DEVICE_RESULT_2026-12-27.md)
- [T02EDGE.py — هفت آزمون مرزی/ترکیبی](calculator/fx_cg50/T02EDGE.py)
- [گزارش CI میزبان T02EDGE — Run #44](https://github.com/EngBehroozNabizad/CASIO-Mohasebat/actions/runs/52148787063)
- [گزارش بازیابی 13 PDF و نمایه 56 سؤال](docs/question-archive/T02_QUESTION_BANK_56_EXTRACTION.md)
- [نمایه CSV اصلاح‌شده 55 سؤال F01/T02](docs/question-archive/T02_QUESTION_BANK_55_INDEX.csv)
- [گزارش ممیزی خروج و بازانتساب T02](docs/question-archive/T02_TYPE_RECLASSIFICATION_2026-12-28.md)
- CI #44: 152 تست میزبان OK؛ T02CHECK=3/3، T02ADV=6/6، T02EDGE=7/7 و py_compile موفق.
- دو RAR ارسالی به 13 PDF استخراج شدند. نمایه قبلی 56 ردیفی F01/T02 پس از ممیزی به 55 ردیف اصلاح شد؛ Q36 مهر 1398 به F06/T17 منتقل شد. داده‌های پنج دسته همچنان 56 رکورد تاریخی را حفظ می‌کنند.
- سؤال 28 آبان 1405 با خانواده F02 و الگوریتم T02 cross-family است و در نمایه جاری 55 سؤال F01/T02 قرار نمی‌گیرد؛ برای شاخه حرارتی مرتبط است.
- گام بعد: اجرای T02EDGE در محیط Python ماشین‌حساب، سپس benchmark و تکمیل بانک سؤال‌ها در دسته‌های 10 تا 12 تایی.


## REV188 — T02EDGE target pass and benchmark probe
- User-reported T02EDGE execution in the calculator Python environment: 7/7 PASS.
- [T02BENCH.py](calculator/fx_cg50/T02BENCH.py) adds a conservative 2-6 node cantilever benchmark sweep with runtime detection for timer and GC memory APIs.
- [Host CI Run #46](https://github.com/EngBehroozNabizad/CASIO-Mohasebat/actions/runs/52151932706): 152 unit tests OK; T02CHECK=3/3, T02ADV=6/6, T02EDGE=7/7, T02BENCH=5/5, py_compile successful.
- Host timing/memory APIs were insufficient for target performance conclusions; T02BENCH still needs to be run in the calculator Python environment.
- Current Master: [MASTER_REFERENCE_CASIO_REV188.md](docs/MASTER_REFERENCE_CASIO_REV188.md).


## به‌روزرسانی REV189
- T02BENCH در محیط Python ماشین‌حساب طبق گزارش مستقیم کاربر 5/5 PASS؛ پاسخ تحلیلی برای 2 تا 6 گره قبول است.
- timer و GC memory API در محیط هدف unavailable گزارش شده‌اند؛ سرعت، حافظه peak و سقف عملی هنوز نامشخص‌اند.
- گام بعدی: طراحی sweep افزایش اندازه کنترل‌شده، با توقف فوری در خطا/کندی غیرعادی؛ بدون ادعای زمان یا حافظه دقیق.


## سیاست جاری Master Reference — REV195

**GitHub در مخزن `EngBehroozNabizad/CASIO-Mohasebat` تنها مرجع Master Reference است. Master جاری در آغاز هر چت مستقیماً از GitHub خوانده می‌شود؛ نسخه کامل بعدی در همان مخزن ثبت و read-back می‌شود و سپس نسخه قبلی از `docs/` حذف می‌شود. Masterها نه در Project Sources و نه در Library قرار می‌گیرند و برای کاربر نیز فایل یا لینک ارسال نمی‌شود؛ پس از موفقیت فقط شماره REV گزارش می‌شود. Project Sources برای PDF آزمون‌های گذشته و منابع مقرراتی باقی می‌ماند.**


## T02 question extraction — Batch 01 (2026-12-28)
- First 10 matrix-linked rows were extracted from the original PDFs and visually checked: 10 records stored in `docs/question-archive/T02_BATCH_01_EXTRACTED.json`.
- Final classification audit (REV197): 1398 Mehr Q36 is F06/T17 and removed from the F01/T02 bank; 1399 Mehr Q6 is retained as F01/T02 after correcting the legacy answer-map label from T03. The final F01/T02 index has 55 rows.
- Open source questions include 1399 Mehr Q17 shear-direction mapping and 1400 Mordad Q11 answer-key-only service-wind/drift assumptions.
- Six batch data-integrity/arithmetic tests passed locally. GitHub Actions Run #49 also passed: 159 tests OK; T02CHECK 3/3, T02ADV 6/6, T02EDGE 7/7, T02BENCH 5/5, T02STRESS 4/4 and py_compile success. Host CI is not emulator/device execution.
- Report: `test-reports/T02_BATCH_01_EXTRACTION_2026-12-28.md`; session log: `logs/2026-12-28-t02-extraction-batch01.md`.
- Historical note: current index and classification were superseded by the REV197 audit; consult the 55-row index and reclassification report above.


## ممیزی تیپ‌ها و رگرسیون سؤال‌محور — REV197
- گزارش ممیزی: [خروج/بازانتساب سؤال‌های T02](docs/question-archive/T02_TYPE_RECLASSIFICATION_2026-12-28.md)؛ دفتر داده‌ای: [JSON](docs/question-archive/T02_TYPE_RECLASSIFICATION_2026-12-28.json).
- نمایه رسمی F01/T02 اکنون 55 ردیف دارد. T02 در کل آرشیو 780 واحد 56 انتساب دارد (55 مورد F01/T02 و یک مورد F02/T02 cross-family). فراوانی جاری: T02=56، T03=10، T17=43 تاریخی؛ T02=56، T03=10، T17=40 فعال.
- رگرسیون میزبان: 1402 مهر Q1، 1403 مرداد Q3 و 1399 مهر Q4؛ Q3 و Q4 در نسخه تخت T02CORE نیز در CI تست تطبیق با میزبان دارند. CI Run #72: 226 تست OK؛ تمام smoke probes و py_compile موفق.
- Q4 مهر 1399: مقادیر پاسخنامه اصلاح شدند؛ لنگر پای ستون چپ=4PL/3 و راست=5PL/3. Q3 مرداد 1403: نسبت نیروی فشاری/کششی=25/26≈0.96154، منطبق با 0.96.
- همه این اجرای تازه در CPython/GitHub Actions میزبان انجام شده‌اند؛ هیچ اجرای جدیدی در شبیه‌ساز Windows یا FX-CG50 فیزیکی انجام نشده است.
- REV197 checkpoint read-back (2026-12-28): regression report Blob `a9e26877a1aa02366994bb90796848b497bc942f`; session log Blob `cc7d38f1c61450140821b4400bb685bfa714038b`; `logs/PROJECT_STATUS.md` now marks REV197 as the verified current Master. CI #72 remains host-only (226 unit tests OK); Windows emulator and physical FX-CG50 execution remain open.
- ادامه رگرسیون T02: سؤال 1403 آبان Q3 با مدل تیر بالایی صلب و دو ستون، نسبت پاسخ `h1/h2=1` (گزینه 2) در تست میزبان و نسخه تخت T02CORE کنترل شد. CI #76 شکست اولیه ناشی از تکیه‌گاه روی slave را ثبت کرد؛ اصلاح با تکیه‌گاه فقط روی master در CI #77 موفق شد: 228 تست واحد OK و smoke probes کامل. این اجرای میزبان است، نه شبیه‌ساز/سخت‌افزار.
- Master جاری REV198؛ Q3 آبان 1403 با نسبت h1/h2=1 در host و flat T02CORE PASS شد. CI #77: 228 تست OK؛ CI #76 شکست اولیه و اصلاح قرارداد rigid-link در تاریخچه حفظ شده‌اند. REV197 پس از راستی‌آزمایی REV198 حذف شد.


## T02 — دسته دوم ده‌سؤالی (2026-12-29)
- گزارش استخراج/پاسخ: `test-reports/T02_BATCH_06_EXTRACTION_2026-12-29.md`.
- داده ساختاریافته: `docs/question-archive/T02_BATCH_06_EXTRACTED.json`.
- گزارش نشست: `logs/2026-12-29-t02-batch-06.md`.
- ده سؤال بررسی‌شده: 1398 مهر Q2/Q6؛ 1399 مهر Q5/Q6/Q17؛ 1400 مرداد Q4/Q5/Q11؛ 1401 دی Q4/Q6.
- دو بازحساب مستقل Q5 و Q11 آزمون مرداد 1400 انجام شد. تست کامل T02CORE و CI این دسته هنوز اجرا نشده‌اند؛ تعارض پاسخنامه 1401 دی Q4 باز است.


## T02 — دسته دوم ده‌سؤالی حل‌شده (2026-12-29)
- هر 10 سؤال با فایل کامل `calculator/fx_cg50/T02CORE.py` اجرا و در CI Run #27 (ID `52569001032`) PASS شدند.
- CI: CPython 3.13.18 / Ubuntu 26.04؛ 244 تست واحد OK؛ `py_compile` موفق.
- گزارش: `test-reports/T02_BATCH_06_EXTRACTION_2026-12-29.md`؛ داده: `docs/question-archive/T02_BATCH_06_EXTRACTED.json`؛ نشست: `logs/2026-12-29-t02-batch-06.md`.
- Q1401-Dey-Q4: خروجی T02 مقدار `2Ph^3/(9EI)` و گزینه2 را تأیید کرد؛ گزینه نهایی 1 پاسخنامه متناقض تشخیص داده شد.
- Q1400-Mordad-Q5: نسبت `Ib/Ic=0.020120` فقط پارامتر کالیبراسیون برای بازتولید نیروی محوری 15kN داده‌شده است و در صورت سؤال صریح نیست؛ لنگر پایه≈375kN.m.
- Q1400-Mordad-Q11: دریفت `0.007504457m` و نسبت `50.0297%`، مشروط به فرض `Vser=0.8V` پاسخنامه.
- شبیه‌ساز Windows و ماشین‌حساب فیزیکی برای این دسته هنوز اجرا نشده‌اند.

- تاریخچه CI: Runهای #6–#26 ناموفق و لاگ‌هایشان حفظ شده‌اند؛ علت‌ها شامل syntax newline، قیود/DOFهای مدل، بارگذاری Q17 و تنظیم سختی Q5/Q11 بودند. Run #27 نهایی با 244 تست OK و py_compile موفق شد.


## ممیزی نامزدهای تازه T02 — REV207
- [گزارش ممیزی نامزدهای خارج از نمایه 55 ردیفی](docs/question-archive/T02_NEW_CANDIDATES_AUDIT_2026-12-29.md)
- پنج نامزد اولیه: 1400 مرداد Q3/Q6، 1401 دی Q5، 1404 خرداد Q1، 1405 آبان Q17؛ هنوز هیچ‌کدام مدل/تست اجراشده ندارند.
- بسته هشتم قبلی تکراری و دارای 4 failure در CI #44 بود؛ فایل آزمایشی حذف و Workflow restore شد.


## وضعیت دسته هشتم T02 — REV210
- فایل: `tests/test_t02_batch08.py`؛ ده شناسه یکتا از 26 سؤال دوبعدی تست‌نشده بانک انتخاب شدند.
- GitHub Actions Run #54، ID `52594538428`، commit `535cd5926ffd466e3bcaf13086d6eff8999389df`: 264 tests — OK؛ هر 10 تست دسته هشتم PASS؛ py_compile موفق.
- دو اصلاح نهایی: قید DOF محوری در دو طره 1404 دی Q59 و آزادسازی جابه‌جایی قائم در مرز تقارن 1404 خرداد Q2. خروجی‌ها با پاسخنامه منطبق شدند.
- گزارش: `test-reports/T02_BATCH_08_REGRESSION_STATUS_2026-12-29.md`؛ نشست: `logs/2026-12-29-t02-batch-08-regression.md`.
- پوشش تست مستقیم: 38/55؛ 16 سؤال 2D و یک Grillage سه‌بعدی بدون تست مستقیم باقی‌اند. JSON استخراج: docs/question-archive/T02_BATCH_08_EXTRACTED.json. نتیجه PASS میزبان جای اجرای شبیه‌ساز یا اعتبارسنجی جامع را نمی‌گیرد.


## وضعیت Runner شبیه‌ساز — 2026-12-30
- REV218 تنها Master جاری است؛ REV217 پس از ثبت/بازخوانی REV218 از docs حذف و fetch آن NOT_FOUND شد.
- Runner T02RUN.py در GitHub ثبت و بازخوانی شد؛ 29 خط و ASCII-only.
- تست بسته‌بندی محلی 3/3 و py_compile موفق روی CPython با فایل‌های probe placeholder؛ اجرای واقعی T02 در این تست انجام نشده است.
- GitHub Actions تازه برای Runner در دسترس نبود؛ Windows FX-CG50 emulator هنوز اجرا نشده است.
- دامنه Runner فعلی 26 probe است، نه 54 سؤال تاریخی.

## وضعیت نهایی رگرسیون T02 — 2026-12-30
- Batch09 در CI #72 بسته شد؛ Batch10 نیز در CI #83 با 280/280 تست و py_compile موفق بسته شد.
- هفت سؤال دوبعدی Batch10 دارای تست سؤال‌محور هستند؛ شش مورد با T02CORE عددی حل شده و یک مورد (1402 اسفند Q60) مفهومی است.
- 53/55 ردیف نمایه تست عددی مستقیم دارند؛ 54/55 سؤال دوبعدی پوشش سؤال‌محور دارند؛ Grillage سه‌بعدی خارج از حل‌گر 2D باقی است.
- اجرای شبیه‌ساز Windows و سخت‌افزار فیزیکی برای Batch10 انجام نشده است؛ T02 هنوز برای استفاده آزمونی تأیید نیست.


## T02UI — اجرای مستقیم و سازگاری نمایشگر (2026-12-31)
- `T02UI.py` برای اجرا از Python File List با کلید RUN طراحی شده است؛ اجرای آن از طریق import در Python Shell لازم نیست.
- تمام متن‌های خروجی و promptها به خط‌های حداکثر 21 کاراکتری شکسته می‌شوند؛ ورودی با prompt کوتاه `> ` دریافت می‌شود.
- تست میزبان برای سقف طول خط اضافه شده است؛ اجرای تست/کامپایل/CI و تأیید تصویری این تغییر هنوز در انتظار است.


## Master Reference جاری — REV222
- REV222 پس از حفظ کامل REV221 و افزودن checkpoint اجرای مستقیم/نمایشگر T02UI ثبت و read-back شد.
- T02UI پیام‌ها را در خطوط حداکثر 21 کاراکتری نمایش می‌دهد و ورودی را با prompt کوتاه دریافت می‌کند.
- اجرای مستقیم از Python File List با RUN باید توسط کاربر روی شبیه‌ساز تأیید شود؛ اجرای Shell/import قبلی جایگزین آن نیست.
- GitHub Actions T02 Ten-Question Regression #90: 287 تست OK؛ آزمون عرض 21 کاراکتر و py_compile موفق. اجرای مستقیم emulator هنوز باید توسط کاربر تأیید شود.


## T02 User Guide and first user-run question — 2026-12-31
- Persian T02 quick-use guide: [docs/T02_USER_GUIDE_FA.md](docs/T02_USER_GUIDE_FA.md). A compact three-page A4 PDF was generated locally for printing; the PDF itself is not stored in GitHub.
- User confirmed direct RUN now opens the node-count prompt without manual import/run.
- User completed 1402 Mehr Q1 using T02UI and reported the requested support reaction matched the expected official answer. Raw numeric output was not supplied in this session, so no independent numeric revalidation is claimed.
- In that idealization, B UX/UY constraints enforce zero axial extension for the vertical and horizontal members; they are kinematic constraints, not a physical support. RZ is nodal rotation; Mz is its conjugate moment, while UX/UY pair with Fx/Fy.


## Checkpoint حل دستی و توقف کنترل‌شده — 2026-12-31
- سؤال ۱ مهر ۱۴۰۲: کاربر اجرای T02UI در emulator و انطباق واکنش هدف را گزارش کرد؛ مقدار خام در گفتگو ثبت نشده است.
- سؤال ۲ مهر ۱۴۰۲: کاربر هر دو قاب الف و ب را در دو اجرای T02UI اجرا کرد و انطباق دقیق با هدف‌های |UX5|=2/3 و |UX5|=5/6 را گزارش کرد.
- طبق گزارش کاربر، 2 از 54 سؤال دستی تکمیل شده و 52 سؤال باقی است. نقطه بازگشت پس از کار فنی: سؤال ۳.
- گزارش نشست: logs/2026-12-31-t02-emulator-questions-01-02.md.
- گزارش آزمون دستی: test-reports/T02_EMULATOR_QUESTIONS_01_02_2026-12-31.md.
- Include axial deformation: گزینه N در T02CORE فعلی EA/L را صفر می‌کند؛ هدف اصلاح، قید دقیق تغییر طول محوری صفر با حفظ نیروی محوری است. روش/پیاده‌سازی/تست هنوز انجام نشده است.


## Include axial deformation — پیاده‌سازی اولیه در دست اعتبارسنجی
- Y: سختی محوری الاستیک EA/L فعال است.
- N: قید دقیق صفر بودن تغییر طول محوری با ضرایب لاگرانژ اعمال می‌شود؛ عضو همچنان نیروی محوری منتقل می‌کند.
- تغییر در src/casio_structural/frame2d.py و calculator/fx_cg50/T02CORE.py ثبت شده است.
- سه تست مستقل برای قید محوری، حفظ خمش و حالت Y افزوده شد.
- CI نهایی: T02 Host Regression Run ID 53033589061 و T02 Ten-Question Regression Run ID 53033589108؛ هر دو 293/293 تست و py_compile موفق. محیط CPython 3.13.18 است.
- محدودیت‌های rank-deficient constraints، force recovery در قیود fully-fixed و benchmark/اجرای emulator هنوز بازند؛ این اصلاح هنوز تأیید نهایی یا تأیید سخت‌افزاری نیست.
- مسیر حل دستی سؤال‌ها پس از سؤال ۲ متوقف است؛ پس از regression کامل و اجرای emulator، از سؤال ۳ ادامه می‌یابد.


## Exact axial-constraint numerical boundary — 2027-01-01
- Added paired host/flat-core regression cases for nearly dependent compatible and incompatible axial constraints.
- These are written tests only; actual project-suite execution is pending. No solver threshold was changed and no pass is claimed.
- See logs/2027-01-01-t02-axial-near-dependency.md and test-reports/T02_AXIAL_NEAR_DEPENDENCY_2027-01-01.md.


## وضعیت جاری T02 — 2027-01-01 (REV235)
- کاربر اجرای T02UI برای Q1 و Q2 مهر 1402 (قاب الف و ب) را با Include axial deformation = N و A=1 و رسیدن به پاسخ‌های درست تأیید کرد.
- مسیر دستی 54 سؤال: 2/54 تکمیل؛ 52 باقی؛ گام بعدی Q3.
- گزارش: `test-reports/T02_Q1_Q2_EXACT_AXIAL_EMULATOR_2027-01-01.md`؛ log: `logs/2027-01-01-t02-q1-q2-exact-axial-emulator-confirmation.md`.


## ادامه مسیر دستی T02 — سؤال چهارم (2027-01-01)
- سؤال چهارم از 54: 1402 مهر Q59، صفحه 32 PDF؛ سؤال 58 همان آزمون سؤال سوم و در بخش REV237 ثبت شده است.
- منبع اصلی PDF از RAR استخراج و SHA-256 برابر `c7d731dce4937482207ded9994259233dea5700f52d143c217a8f6d4da0573d2` شد.
- پاسخنامه: مقدار مرزی `x=5L/6`، گزینه 2. مدل دستی پیشنهادی T02UI: طره BC به طول L/2، B گیردار، C آزاد؛ دو تحلیل بار واحد Fx و Mz با خروجی UX_C.
- وضعیت: سؤال انتخاب و منبع/مدل بازبینی شده؛ اجرای دستی T02UI در emulator هنوز در انتظار ورودی و خروجی کاربر است. شمار 3/54.


## جزوه آزمون — بازنگری خودبسندگی Q58/Q59 (2027-01-01)
- فایل مرجع: docs/EXAM_STUDY_BOOKLET.md (16,957 نویسه؛ read-back دقیق).
- گزارش نشست: logs/2027-01-01-booklet-self-contained-q58-q59.md.
- صفحات 31 و 32 PDF مهر 1402 از آرشیو ارسالی استخراج و تصویری بازبینی شدند؛ SHA-256 فایل PDF: c7d731dce4937482207ded9994259233dea5700f52d143c217a8f6d4da0573d2.
- فصل Q58 اکنون متن کامل، هندسه AB=L و BC=CD=L/2، تکیه‌گاه‌ها، مفصل داخلی، بارها و دو ضریب جابه‌جایی را دارد.
- فصل Q59 هندسه کامل شامل بازوی L/3، محل نیرو، نقطه میانی قراردادی C و محدودیت مسیر کاهش‌یافته پاسخنامه را ثبت می‌کند.
- هیچ PDF توسط دستیار ساخته نشده است؛ PDF محلی بر عهده کاربر است.


## تأیید نهایی انتشار جزوه و Master — 2027-01-01
- جزوه Markdown نهایی: 16,957 نویسه؛ blob SHA=021ea3b18f10768d5512e5fcfdfc7aaae50b9c17.
- Master جاری: docs/MASTER_REFERENCE_CASIO_REV241.md؛ blob SHA=23785c8995c9885dd5702bd3792ed7044c14698f؛ read-back موفق.
- Master REV240 حذف و از GitHub با NOT_FOUND تأیید شد؛ در docs فقط REV241 باقی است.
- فرمان‌های LaTeX با یک backslash ذخیره شده‌اند؛ PDF توسط دستیار ساخته نشده است.

## مسیر دستی T02 — سؤال پنجم: Q60 مهر 1402 (2027-01-01)
- انتخاب Q60 پس از Q1، Q2، Q58 و Q59؛ Q3 دفترچه خارج از T02 است.
- PDF اصلی 1402 - مهر.pdf با SHA-256 برابر c7d731dce4937482207ded9994259233dea5700f52d143c217a8f6d4da0573d2 از RAR کاربر استخراج شد؛ صفحات 32–33 بازبینی تصویری شدند.
- پاسخنامه: Δ1=PL³/(3EI)، Δ2=PL³/(12EI)، نسبت 4، گزینه 2.
- گام بعد: اجرای مدل سازه (1) در T02UI با L=E=I=A=P=1 و N؛ خروجی مورد انتظار UX رأس=+1/3. اجرای T02UI برای Q60 هنوز انجام نشده.
- گزارش: logs/2027-01-01-t02-manual-q5-1402-mehr-q60.md.

## Q60 مهر 1402 — نتیجه سازه (1) و حل مرجع (2027-01-01)
- کاربر اجرای T02UI سازه (1) را تأیید کرد: UX رأس=+1/3 در مدل L=E=I=A=P=1؛ transcript خام در دسترس نیست.
- پاسخنامه: Δ1=PL³/(3EI)، Δ2=PL³/(12EI)، نسبت=4، گزینه 2.
- سازه (2) هنوز در T02UI اجرا نشده؛ مدل دقیق قید نقطه C/rigid-link باید پیش از ادعای اعتبارسنجی تعیین شود.
- گزارش: logs/2027-01-01-t02-manual-q5-1402-mehr-q60.md (انتخاب) و logs/2027-01-01-t02-q60-model1-and-reference-solution.md (نتیجه و حل مرجع).
- قاعده کاربر: هر سؤال از ابتدا تا انتها در یک پیام واحد ارائه شود.


## آخرین حل دستی آزمون
- سؤال ۳ مهر ۱۴۰۲: کنترل واژگونی ساختمان سه‌طبقه؛ پاسخ ۳/۶۲، گزینه ۲. جزئیات خودبسنده در `docs/EXAM_STUDY_BOOKLET.md`، فصل سوم؛ گزارش نشست در `logs/2027-01-01-mehr-1402-q3-solution.md`.


## T02-1398-Mehr-Q2 — نتیجه اجرای گزارش‌شده کاربر (2027-01-01)
- کاربر خروجی لنگر پای ستون بلند را 0.55555555555555 گزارش کرد؛ مقدار با 5/9 و گزینه 1 منطبق است.
- اجرای برنامه در سطح گزارش مستقیم کاربر ثبت شده؛ خروجی خام/تصویر در مخزن موجود نیست.
- اعتبارسنجی مستقل مدل و پاسخنامه انجام نشده؛ این مورد PASS مستقل یا تأیید سخت‌افزاری نیست.
- جزوه به دلیل نبود صورت کامل و داده‌های خودبسنده سؤال تغییر نکرده است.
- گزارش: logs/2027-01-01-t02-1398-mehr-q2-user-result.md.


## T02-1398-Mehr-Q6 — نتیجه اجرای گزارش‌شده کاربر (2027-01-01)
- کاربر اجرای سؤال Q6 مهر ۱۳۹۸ با T02UI را گزارش کرد: 0.14285714285714285714285714285714.
- مقدار با 1/7 و پاسخ مرجع لنگر A برابر PL/7، گزینه ۳، منطبق است.
- اجرای T02UI گزارش مستقیم کاربر است؛ خروجی خام/تصویر ارائه نشده است. تست مدل‌محور میزبان Batch06 قبلاً PASS بوده و در این نوبت تکرار نشده است.
- اعتبارسنجی مستقل کامل مدل/هندسه و اجرای سخت‌افزار فیزیکی ادعا نمی‌شود.
- گزارش: logs/2027-01-01-t02-1398-mehr-q6-user-result.md.


## مسیر دستی T02 — سؤال بعدی: T02-1399-Mehr-Q5 (2027-01-01)
- سؤال بعدی از بانک فعال: مهر ۱۳۹۹، سؤال ۵؛ تیپ F01/T02 و بدون حذف تأییدشده.
- منبع «1399 - مهر.pdf»، صفحه ۵، استخراج و تصویری بازبینی شد؛ SHA-256=a6629e942f1c56f223d68df6e14466ea06e6519b3d02c812247a85974947ce6d.
- پاسخ تحلیلی/پاسخنامه: Δ=PL³/(7EI)، گزینه ۳.
- مدل T02UI: چهار گره؛ دو rigid link از پایه‌های مفصلی به سر ستون‌ها؛ یک تیر بالایی بدون تغییرشکل محوری؛ جزئیات ورودی کامل در فصل چهارم جزوه و گزارش نشست.
- خروجی مورد انتظار در نرمال‌سازی L=E=I=A=P=1: UX گره‌های ۲ و ۴ برابر 1/7. اجرای دقیق این ورودی در T02UI هنوز در انتظار کاربر است.
- گزارش: logs/2027-01-01-t02-1399-mehr-q5-selected-and-model.md.


## T02-1399-Mehr-Q6 تأیید و انتخاب Q4 — 2027-01-01
- کاربر تأیید کرد اجرای کامل Q6 مهر ۱۳۹۹ به پاسخ درست رسیده است؛ عدد خام خروجی در پیام تأیید ذکر نشده.
- سؤال بعدی بانک فعال: Q4 مهر ۱۳۹۹، صفحه ۴؛ پاسخ تحلیلی لنگر پای ستون چپ 4PL/3، گزینه ۲.
- مدل T02UI: دو ستون طره‌ای با axial=N و یک خرپای افقی معادل فنر رابط، E=1 و A=3 در مدل نرمال‌شده.
- خروجی مورد انتظار قدرمطلق Mz گره ۱ برابر 4/3؛ اجرای UI هنوز pending.
- گزارش: logs/2027-01-01-t02-1399-mehr-q4-solution-and-model.md.

## T02 — توضیح معادل‌سازی فنر رابط با خرپا (2027-01-01)
- فصل ششم جزوه به علت تفاوت خرپا و Frame برای فنر افقی سؤال ۴ مهر ۱۳۹۹ افزوده شد.
- خرپای افقی با EA/L=ks معادل فنر محوری است؛ در مدل نرمال‌شده Q4 مقدار EA/L=3 است.
- Frame با E=3، A=1 و I=1 فقط از نظر EA/L برابر 3 می‌شود، اما EI=3 و سختی خمشی/برشی اضافی دارد؛ بنابراین معادل فنر خالص نیست.
- سورس calculator/fx_cg50/T02CORE.py، تابع frame_local_stiffness، خوانده شد و وجود بلوک محوری و بلوک خمشی تأیید شد.
- کاربر نتیجه درست مدل خرپایی و نتیجه نادرست مدل Frame را گزارش کرده است؛ عدد خروجی Frame ارائه نشده.
- تست مقایسه‌ای تازه اجرا نشده؛ سخت‌افزار فیزیکی آزمایش نشده.
- گزارش نشست: logs/2027-01-01-t02-spring-truss-vs-frame-explanation.md.


## T02-1403-Mordad-Q3 — حل کامل و آماده‌سازی اجرای دستی (2027-01-01)
- صورت و شکل صفحه ۴ PDF اصلی از آرشیو کاربر استخراج و تصویری بازبینی شد؛ SHA-256 فایل: c9c2ed61b7edc3a642d0299f70b01b7dddbc5d46fa42571f2f9e5221b0e2a0ba.
- هندسه: ارتفاع ۴ m، دهانه‌های ۶ و ۳ m؛ دو مهاربند با سطح مقطع برابر؛ بار افقی در گره بالایی چپ.
- حل تحلیلی: |Nc|/Nt=25/26=0.961538...؛ پاسخنامه گزینه ۴، ۰٫۹۶.
- مدل کاهش‌یافته T02UI، تمام گره‌ها/اعضا/قیود/بارها و ترتیب ورودی در فصل هفتم جزوه و گزارش نشست ثبت شد.
- این سؤال قبلاً در CI میزبان و نسخه تخت T02CORE (CI #66 و #67) PASS شده؛ تست CI در این نوبت تکرار نشد و این مورد توسعه جدید الگوریتم محسوب نمی‌شود.
- خروجی مورد انتظار نرمال‌شده: |Nc|=0.68678946، Nt=0.71426104؛ این‌ها نتیجه تحلیلی‌اند، نه خروجی اجرای UI.
- اجرای دستی T02UI توسط کاربر و آزمایش سخت‌افزار فیزیکی هنوز pending است.
- گزارش: logs/2027-01-01-t02-1403-mordad-q3-solution.md.

## انتخاب مدل در T02-1403-Mordad-Q3
- توضیح مقایسه مدل کاهش‌یافته ۴ گره/۲ Truss با مدل ۶ گره/۷ Truss و شرایط معادل‌بودن سینماتیکی در فصل ۷-۸ جزوه افزوده شد.
- هفت Truss فقط وقتی فرض تغییرشکل محوری ناچیز تیر/ستون را بازنمایی می‌کند که پنج عضو افقی/قائم محوری صلب باشند؛ سختی بسیار بزرگ متناهی تقریب است و ممکن است بدشرطی ایجاد کند.
- برای نسبت نیروی دو مهاربند، مدل کاهش‌یافته با Rigid Link و دو Truss مستقیم‌تر است؛ برای پاسخ کامل قاب باید رفتار Frame و EI حفظ شود.
