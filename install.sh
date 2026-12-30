#!/data/data/com.termux/files/usr/bin/bash
# TG OSINT Toolkit — Termux installer
set -e

echo "[*] بروزرسانی مخازن..."
pkg update -y >/dev/null
pkg install -y python termux-api git >/dev/null

chmod +x tg_osint.py

# اضافه کردن alias برای اجرای سریع
SHELLRC="$HOME/.bashrc"
if ! grep -q "tg-osint" "$SHELLRC" 2>/dev/null; then
    echo "alias tg-osint='python $(pwd)/tg_osint.py'" >> "$SHELLRC"
    echo "[✓] alias اضافه شد: tg-osint"
fi

echo "[✓] نصب کامل شد."
echo "اجرا:  python tg_osint.py"
echo "یا از هر مسیری:  tg-osint"
