# گزارش بسته آزمایش مسیرهای پیشرفته T02 برای FX-CG50 — 2026-12-27

## هدف
پس از اجرای موفق T02CHECK (3/3) و T02COMPAT (17/17 طبق گزارش کاربر)، شش مسیر اصلی T02 برای آزمایش مرحله‌ای در محیط Python ماشین‌حساب انتخاب شدند.

## فایل آزمایش ماشین‌حساب
- `calculator/fx_cg50/T02ADV.py`
- 4,151 کاراکتر، 133 خط، ASCII-only؛ زیر محدودیت 300 خط Script Editor.
- فقط وابستگی آن `from T02CORE import analyze` است؛ T02CORE باید در همان پوشه Python باشد.
- شش سناریو: release دورانی، فنر انتقالی، rigid link، عضو خرپایی، کرنش/انحنای اولیه قاب، جابه‌جایی تحمیلی تکیه‌گاه.
- خروجی مورد انتظار: `RESULT: 6 / 6` و `ALL CHECKS PASSED`.
- این بسته یک smoke/regression probe کوچک است؛ همه ترکیب‌ها و حالات مرزی هر قابلیت را پوشش نمی‌دهد.

## نتایج اجرای واقعی CI میزبان
- Workflow: `T02 Host Regression`
- Run number: 40
- Run ID: `52143652027`
- Job ID: `161238160748`
- Commit اجراشده: `29eee468b9dbb88f74e364c8c0a3f01cb9ca8e78`
- محیط: GitHub Actions، Ubuntu 26.04.1، CPython 3.13.18.
- فرمان تست واحد: `python -m unittest discover -s tests -v`
- خروجی: `Ran 150 tests in 0.082s` و `OK`.
- اجرای `T02CHECK.py) در workflow موفق و `ALL CHECKS PASSED`.
- اجرای `T02ADV.py) در workflow:
  - RELEASE: PASS
  - TRANSLATIONAL SPRING: PASS
  - RIGID LINK: PASS
  - TRUSS: PASS
  - INITIAL DEFORMATION: PASS
  - PRESCRIBED DISPLACEMENT: PASS
  - `RESULT: 6 / 6`
  - `ALL CHECKS PASSED`
- فرمان `python -m py_compile ... T02ADV.py ...` موفق؛ workflow با conclusion=success پایان یافت.
- لینک اجرا: https://github.com/EngBehroozNabizad/CASIO-Mohasebat/actions/runs/52143652027

## تفکیک وضعیت
| مورد | وضعیت |
|---|---|
| T02ADV.py نوشته و در GitHub ثبت شده | بله؛ read-back موفق |
| ASCII-only و 133 خط | کنترل شد |
| دو تست harness جدید | در مجموعه CI اجرا شدند |
| 150 تست میزبان | PASS |
| T02CHECK در میزبان | PASS |
| T02ADV در میزبان | 6/6 PASS |
| py_compile | موفق |
| T02ADV در محیط Python ماشین‌حساب | هنوز اجرا نشده |
| مسیرهای پیشرفته روی ماشین‌حساب | هنوز تأیید نشده |
| اعتبارسنجی مستقل جامع مهندسی | انجام نشده |
| benchmark سرعت/حافظه | انجام نشده |

## گام بعد
1. فقط `T02ADV.py` را از GitHub دریافت کنید.
2. آن را کنار `T02CORE.py` و فایل‌های قبلی در همان پوشه Python قرار دهید.
3. `T02CORE.py` و `T02CHECK.py` را تغییر ندهید.
4. از File List فقط `T02ADV.py` را اجرا کنید.
5. نتیجه واقعی را گزارش کنید. انتظار: شش مورد PASS و `RESULT: 6 / 6`.
6. در صورت شکست، نام مورد و متن دقیق خطا ثبت شود؛ هیچ موردی پیشاپیش قبول فرض نمی‌شود.

## محدودیت نتیجه
PASS شدن CI روی CPython، اجرای MicroPython 1.9.4 یا سخت‌افزار FX-CG50 را اثبات نمی‌کند. حتی اجرای موفق T02ADV در ماشین‌حساب نیز فقط شش سناریوی مشخص را تأیید می‌کند، نه همه شاخه‌های حل‌گر یا تمام 56 سؤال فعال T02.
