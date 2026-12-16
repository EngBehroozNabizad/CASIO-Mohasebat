# گزارش آزمون محلی بسته CASIO_MENU_PRODUCTION_02

تاریخ: 2026-12-17

## هدف
ساخت نسخه تمیز منوی مرکزی بدون DEBUG، با entry point مناسب اجرای import-based در Casio و مکث پس از اجرای ماژول/انتخاب نامعتبر.

## فایل‌ها
- README_FA.txt
- main.py
- test00.py
- math01.py
- mat3.py
- beam03.py

## نتایج آزمون محلی
| آزمون | نتیجه |
|---|---|
| ZIP integrity / testzip | PASS |
| وجود دقیق شش فایل | PASS |
| ASCII بودن پنج فایل Python | PASS |
| CRLF بودن پنج فایل Python | PASS |
| compile پنج فایل Python | PASS، 5/5 |
| نبود DEBUG در main.py | PASS |
| نبود شرط if __name__ در entry point | PASS |
| فراخوانی مستقیم run() در انتهای main.py | PASS |
| مکث پس از ماژول و انتخاب نامعتبر | PASS |
| اجرای import-entry | PASS |
| انتخاب نامعتبر 5 | PASS |
| گزینه 1، self-test | PASS، 4/4 |
| گزینه 2، ورودی 3 و 4 | PASS؛ مساحت 12، قطر 5، سینوس نزدیک 0.5 |
| گزینه 3، ماتریس | PASS، 8/8 |
| گزینه 4، beam مرجع | PASS؛ As≈1072.1221، a≈67.2704، Mn=200 |
| بازگشت به منو و خروج 0 | PASS |

## وضعیت
این گزارش مربوط به Python رایانه است. اجرای بسته تمیز روی شبیه‌ساز FX-CG50 و سخت‌افزار فیزیکی هنوز انجام نشده است.
