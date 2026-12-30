# TG OSINT Toolkit (Termux)

جعبه‌ابزار خط فرمان برای OSINT تلگرام که در **Termux** روی اندروید اجرا می‌شه.

## ✨ امکانات
- 📱 رابط تعاملی فارسی + رنگ
- 🔍 جستجو در ابزارها با کلیدواژه
- 📂 دسته‌بندی: جستجو / ربات / CLI
- 🚀 اجرای خودکار: لینک‌ها با `termux-open-url` باز می‌شن
- ⚙️  ابزارهای CLI نصب و اجرا می‌شن (pipx / pip / git)
- 📋 کپی لینک در کلیپ‌بورد اگه باز کردن ممکن نبود

## 📦 نصب

### روش ۱: کلون مستقیم
```bash
pkg install python termux-api git
git clone https://github.com/USER/tg-osint.git
cd tg-osint
python tg_osint.py
