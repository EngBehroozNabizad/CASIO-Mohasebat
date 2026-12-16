# گزارش آزمون محلی بسته CASIO_MENU_PRODUCTION_01

تاریخ: 2026-12-17

## هدف
ساخت نسخه تمیز منوی مرکزی بدون پیام‌های DEBUG و حفظ رفتار entry point سازگار با اجرای import-based در Casio.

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
| import-entry با ورودی 0 | PASS؛ منو و EXIT چاپ شدند |

## وضعیت
این گزارش مربوط به Python رایانه است. اجرای بسته تمیز روی شبیه‌ساز FX-CG50 و سخت‌افزار فیزیکی هنوز انجام نشده است.
