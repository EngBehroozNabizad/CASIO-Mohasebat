# پروژه Casio Mohasebat

## وضعیت جاری — 2026-12-25 / REV177

- کاربر تأیید کرده REV176 در Project Sources جایگزین نسخه قبل شده است؛ بنابراین Project Sources برابر REV176 است تا کاربر REV177 را دریافت و شخصاً جایگزین کند.
- Master جاری GitHub پس از ثبت این بازنگری: docs/MASTER_REFERENCE_CASIO_REV177.md.
- مخزن انحصاری: EngBehroozNabizad/CASIO-Mohasebat؛ مالک EngBehroozNabizad؛ branch main؛ RASTA خارج از محدوده است.
- T02 در سورس میزبان تکمیل شده بود؛ نسخه flat و ASCII برای fx-CG50 اکنون در calculator/fx_cg50/T02CORE.py و T02CHECK.py ثبت شده است.
- T02 host port: 145/145 تست موفق در CPython 3.13.18؛ سه مدل مرجع در T02CHECK روی میزبان 3/3 PASS؛ py_compile موفق.
- اجرای واقعی MicroPython/FX-CG50 هنوز انجام نشده؛ T02 هنوز برای استفاده آزمونی تأیید نیست. رابط ورودی سؤالات و حل 56 سؤال فعال T02 باقی است.
- ClassPad 330 برنامه‌پذیر با زبان Program داخلی شبیه BASIC است اما Python اجرا نمی‌کند؛ برای این پروژه انتخاب نشد. بستر اصلی همچنان FX-CG50 است.
- خرید FX-CG50 تا عبور از تست شبیه‌ساز، آزمون سؤالات و ارزیابی سرعت/حافظه تأیید نمی‌شود.

## لینک‌های T02 برای آزمایش FX-CG50
- [T02CORE.py](calculator/fx_cg50/T02CORE.py)
- [T02CHECK.py](calculator/fx_cg50/T02CHECK.py)
- [راهنمای انتقال و آزمون](docs/T02_FXCG50_PORT.md)
- [ارزیابی ClassPad 330](docs/CLASSPAD_330_FEASIBILITY.md)
- [تصمیم انتخاب بستر DEC-0011](decisions/DEC-0011-calculator-platform-selection.md)
- [گزارش CI نسخه FX-CG50](test-reports/T02_FXCG50_HOST_PORT_2026-12-25.md)
- [GitHub Actions Run 51688214485](https://github.com/EngBehroozNabizad/CASIO-Mohasebat/actions/runs/51688214485)

## وضعیت T02
- موتور عمومی تحلیل خطی قاب دوبعدی و خرپای محوری در src/casio_structural/frame2d.py است.
- نسخه ماشین‌حساب فقط پیام‌های خطا را ASCII کرده و در فایل مستقل T02CORE.py قرار دارد.
- T02CHECK سه حالت بسته را آزمایش می‌کند: طره، تیر دوسر ساده با بار گسترده و تیر دو دهانه پیوسته.
- فایل T02CORE دارای 724 خط است؛ در FX-CG50 آن را با OPEN ویرایش نکنید؛ فقط از طریق import توسط T02CHECK اجرا شود.
- گام بعد: انتقال به شبیه‌ساز و اجرای واقعی. در صورت شکست، T02 اصلاح می‌شود و شروع T09 متوقف می‌ماند.

## ساختار
| برنامه‌نویسی و انتقال | فایل‌های Python مخصوص FX-CG50 و T02CHECK آماده‌اند؛ اجرای شبیه‌ساز هنوز باز است. |
