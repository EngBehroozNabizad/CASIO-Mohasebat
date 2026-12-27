# گزارش ساخت و آزمون میزبان T02COMPAT — 2026-12-27

## هدف
پس از اجرای موفق T02CHECK، ممیزی ایستای T02CORE نشان داد کد علاوه بر `_enumerate` از builtinها و رفتارهای `all`, `any`, `map`, `sorted`, `sum`, `zip`, `set`, `max(key=...)`, `isinstance`, `type`, `dict.keys()`, `dict.items()`, `dict.get()`, `tuple` و `range` استفاده می‌کند. وجود این موارد در محیط محدود Python ماشین‌حساب هنوز به‌طور مستقل اثبات نشده است.

## فایل تشخیصی
- `calculator/fx_cg50/T02COMPAT.py`؛ Blob: `1c803457e009e4534a235e4b39e1b692f476378c`.
- 1,680 کاراکتر، 46 خط، ASCII-only.
- 17 تست کوچک مستقل؛ بدون import از T02CORE تا بررسی builtinها از اجرای موتور تفکیک شود.
- خروجی موفق مورد انتظار: `RESULT: 17 / 17` و `ALL CHECKS PASSED`.

## تست میزبان واقعی
- محیط: CPython 3.13.5 در ابزار Python داخلی.
- اجرای مستقیم متن دقیق T02COMPAT: 17/17 PASS.
- آزمون harness میزبان: دو تست، 0.002s، OK:
  1. ASCII-only و کمتر از 300 خط.
  2. اجرای probe و کنترل خروجی 17/17.
- تست harness در GitHub ثبت شده است: `tests/test_fx_cg50_compat_probe.py`؛ Blob: `41cbe7f54e51b28be8eaf30e4d91d0f0151a2fa1`.
- این اجرا، شبیه‌سازی MicroPython نیست و CI GitHub برای این دو تست در این مرحله اجرا/گزارش نشده است.

## وضعیت تفکیکی
| مورد | وضعیت |
|---|---|
| ساخت T02COMPAT.py | انجام شد |
| ثبت GitHub و read-back | انجام شد |
| اجرای T02COMPAT روی CPython | 17/17 PASS |
| تست harness میزبان | 2/2 PASS |
| اجرای T02COMPAT در محیط FX-CG50 | هنوز انجام نشده |
| سازگاری همه builtinها در MicroPython | هنوز تأیید نشده |
| تست مسیرهای پیشرفته solver | باز |
| benchmark سرعت/حافظه | باز |

## اقدام بعد
فایل T02COMPAT.py را در همان پوشه Python ماشین‌حساب منتقل و از File List اجرا کنید. T02CORE و T02CHECK را تغییر ندهید. خروجی واقعی یا نام تست و خطای دقیق را گزارش کنید.
