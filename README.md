# TG OSINT Toolkit (Termux)

A command-line Telegram OSINT toolbox for **Termux on Android**.

## Features
- Interactive terminal UI with colors
- Keyword search across all tools
- Categories: Search / Bots / CLI Tools
- Auto-open URLs via `termux-open-url`
- Auto-install & run CLI tools (pipx / pip / git)
- Clipboard fallback if opening fails

## Install

### Option 1 — Direct clone
```bash
pkg install python termux-api git
git clone https://github.com/mrx3421/Osint-telegram.git
cd Osint-telegram
python tg_osint.py
