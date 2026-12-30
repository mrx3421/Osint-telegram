#!/data/data/com.termux/files/usr/bin/bash
# TG OSINT Toolkit — Termux installer
set -e

echo "[*] Updating package lists..."
pkg update -y >/dev/null
pkg install -y python termux-api git >/dev/null

chmod +x tg_osint.py

SHELLRC="$HOME/.bashrc"
if ! grep -q "tg-osint" "$SHELLRC" 2>/dev/null; then
    echo "alias tg-osint='python $(pwd)/tg_osint.py'" >> "$SHELLRC"
    echo "[+] Alias added: tg-osint"
fi

echo "[+] Installation complete."
echo "Run:  python tg_osint.py"
echo "Or from anywhere:  tg-osint"
