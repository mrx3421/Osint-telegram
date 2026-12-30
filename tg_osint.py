#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
TG OSINT Toolkit — نسخه خط فرمان ترموکس
اجرا:  python tg_osint.py
"""

import os
import shutil
import subprocess

# ─── رنگ‌ها ─────────────────────────────
class C:
    R="\033[0m"; B="\033[1m"; DIM="\033[2m"
    RED="\033[31m"; GRN="\033[32m"; YEL="\033[33m"
    BLU="\033[34m"; CYN="\033[36m"

# ─── داده‌ها ─────────────────────────────
TOOLS = [
    {"n":"Telegago","c":"search","u":"https://cse.google.com/cse?cx=006368593537057042503:efxu7xprihg",
     "d":"Google CSE روی t.me و telegram.me، بدون اکانت"},
    {"n":"TelegramDB","c":"search","u":"https://telegramdb.org",
     "d":"کانال/گروه، resolve آیدی و یوزرنیم (نسخه وب)"},
    {"n":"TGStat","c":"search","u":"https://tgstat.com",
     "d":"آنالیتیکس کانال: رشد عضو، ریچ، citation index"},
    {"n":"Telemetr.io","c":"search","u":"https://telemetr.io",
     "d":"رتبه‌بندی کشور/دسته، رصد رویداد، API"},
    {"n":"lyzem","c":"search","u":"https://lyzem.com",
     "d":"جستجوی پست، کانال، گروه، Telegraph"},
    {"n":"TGScope","c":"search","u":"https://github.com/search?q=TGScope+telegram",
     "d":"کاتالوگ کانال عمومی با فیلتر موضوع/زبان/عضو",
     "hint":"در گیت‌هاب جستجو کن یا با نام در Google جستجو کن."},
    {"n":"tgkit","c":"search","u":"https://github.com/search?q=tgkit+telegram",
     "d":"username به numeric ID، channel finder",
     "hint":"در گیت‌هاب جستجو کن."},
    {"n":"Google dork","c":"search","u":"https://www.google.com/search?q=site%3At.me+",
     "d":"site:t.me \"keyword\" — سریع‌ترین مسیر"},
    {"n":"Yandex aggregator","c":"search","u":"https://yandex.com/search/?text=site%3At.me+",
     "d":"جستجو در ۱۷ تجمیع‌کننده آرشیو"},
    {"n":"cybdetective archive","c":"search","u":"https://cybdetective.com/telegram",
     "d":"۲۰+ لینک آرشیو وب برای هر لینک t.me"},
    {"n":"tgdb.org","c":"search","u":"https://tgdb.org",
     "d":"گروه‌هایی که کاربر دیده شده، نام‌های آرشیوی"},
    {"n":"SangMata_beta_bot","c":"bot","u":"https://t.me/SangMata_beta_bot",
     "d":"تاریخچه نام و یوزرنیم کاربر با آیدی"},
    {"n":"creationdatebot","c":"bot","u":"https://t.me/creationdatebot",
     "d":"تاریخ تقریبی ساخت اکانت"},
    {"n":"usinfobot","c":"bot","u":"https://t.me/usinfobot",
     "d":"آیدی به نام، لینک، داده آرشیوی"},
    {"n":"unamer_search_bot","c":"bot","u":"https://t.me/unamer_search_bot",
     "d":"مالکان قبلی یوزرنیم، تاریخ تغییر نام"},
    {"n":"getchatlistbot","c":"bot","u":"https://t.me/getchatlistbot",
     "d":"گروه‌هایی که کاربر عضو آن‌هاست"},
    {"n":"UniversalSearchSmartBot","c":"bot","u":"https://t.me/UniversalSearchSmartBot",
     "d":"ایمیل، نام قدیمی، آواتار، چند ربات هم‌زمان"},
    {"n":"TelPulseBot","c":"bot","u":"https://t.me/TelPulseBot",
     "d":"تحلیل پیام، گروه‌ها، تاریخ نام، گیفت، استیکر"},
    {"n":"starget_bot","c":"bot","u":"https://t.me/starget_bot",
     "d":"پروفایل روان‌شناختی AI: علایق، سن، جنسیت"},
    {"n":"InvestigatorRobot","c":"bot","u":"https://t.me/InvestigatorRobot",
     "d":"تاریخچه نام و یوزرنیم از دیتابیس خارجی"},
    {"n":"TGSherlock","c":"cli","u":"",
     "d":"پنل وب محلی، مانیتور زنده، آلرت، sweeps کلیدواژه",
     "install":"pipx install tgsherlock || pip install tgsherlock",
     "cmd":"tgsherlock"},
    {"n":"TgWitness","c":"cli","u":"https://github.com/search?q=TgWitness+telegram",
     "d":"اکسپورت و تأیید اعتبار آرشیو تلگرام، گزارش تغییرات",
     "hint":"مخزن گیت‌هاب را پیدا و دستورالعملش را دنبال کن."},
    {"n":"Telepathy","c":"cli","u":"https://github.com/Cisc0-gif/Telepathy",
     "d":"آرشیو چت، memberlist، top poster، نقشه پیام",
     "install":"git clone https://github.com/Cisc0-gif/Telepathy ~/Telepathy && cd ~/Telepathy && pip install -r requirements.txt",
     "cmd":"cd ~/Telepathy && python Telepathy.py"},
    {"n":"telegram-channel-scraper","c":"cli",
     "u":"https://github.com/search?q=telegram-channel-scraper",
     "d":"اسکرپ کانال عمومی بدون API key از t.me/s/<channel>",
     "hint":"ریپو را پیدا کن و اسکریپت پایتونش را اجرا کن."},
    {"n":"Group Joiner","c":"cli",
     "u":"https://github.com/search?q=telegram+group+joiner",
     "d":"عضویت خودکار در چند گروه/کانال برای رصد موضوع",
     "hint":"اسکریپت مناسب را از گیت‌هاب پیدا کن."},
    {"n":"Phone Number Checker","c":"cli",
     "u":"https://github.com/search?q=telegram+phone+number+checker",
     "d":"بررسی اتصال شماره به اکانت تلگرام",
     "hint":"اسکریپت/ربات مناسب را جستجو کن."},
]

CATS = {"all":"همه","search":"جستجو","bot":"ربات","cli":"ابزار خط فرمان"}

# ─── کمکی‌ها ─────────────────────────────
def clear():
    os.system("clear" if os.name == "posix" else "cls")

def copy_text(text):
    for cmd in (["termux-clipboard-set"],
                ["xclip","-selection","clipboard"],
                ["pbcopy"]):
        if shutil.which(cmd[0]):
            try:
                subprocess.run(cmd, input=text.encode("utf-8"), check=True)
                return True
            except Exception:
                pass
    return False

def open_url(url):
    """باز کردن لینک با termux-open-url یا xdg-open یا am"""
    if not url:
        return False
    for cmd in (["termux-open-url", url],
                ["xdg-open", url],
                ["open", url]):
        if shutil.which(cmd[0]):
            try:
                subprocess.Popen(cmd,
                                 stdout=subprocess.DEVNULL,
                                 stderr=subprocess.DEVNULL)
                return True
            except Exception:
                pass
    if shutil.which("am"):
        try:
            subprocess.Popen(
                ["am","start","-a","android.intent.action.VIEW","-d",url],
                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            return True
        except Exception:
            pass
    print(f"{C.YEL}باز کردن خودکار ممکن نشد.{C.R}")
    print(f"  لینک: {C.BLU}{url}{C.R}")
    if copy_text(url):
        print(f"{C.GRN}لینک در کلیپ‌بورد کپی شد.{C.R}")
    return False

def run_shell(cmd):
    print(f"{C.DIM}$ {cmd}{C.R}\n")
    try:
        subprocess.run(cmd, shell=True)
    except Exception as e:
        print(f"{C.RED}خطا: {e}{C.R}")

def handle_cli(tool):
    cmd  = tool.get("cmd")
    inst = tool.get("install")
    if not cmd:
        print(f"{C.YEL}این ابزار دستور مستقیم ندارد.{C.R}")
        print(f"{tool['d']}")
        if tool.get("hint"):
            print(f"{C.DIM}راهنما: {tool['hint']}{C.R}")
        if tool.get("u"):
            if input("\nلینک را باز کنم؟ [Y/n]: ").strip().lower() != "n":
                open_url(tool["u"])
        return
    # فقط دستور ساده را با which چک کن
    simple = not any(x in cmd for x in ("&&",";","|"))
    if simple:
        prog = cmd.split()[0]
        if not shutil.which(prog):
            print(f"{C.YEL}دستور «{prog}» یافت نشد.{C.R}")
            if inst:
                print(f"نصب: {C.CYN}{inst}{C.R}")
                if input("نصب کنم؟ [y/N]: ").strip().lower() == "y":
                    run_shell(inst)
                else:
                    return
            else:
                return
    run_shell(cmd)

def show_tool(tool):
    clear()
    tag = {"search":"🔍","bot":"🤖","cli":"⌨"}.get(tool["c"],"•")
    print(f"{C.B}{C.CYN}{tag} {tool['n']}{C.R}  "
          f"{C.DIM}[{CATS.get(tool['c'], tool['c'])}]{C.R}")
    print(f"{C.DIM}{tool['d']}{C.R}")
    if tool.get("u"):
        print(f"{C.BLU}{tool['u']}{C.R}")
    print()
    if tool["c"] in ("search", "bot"):
        if tool.get("u"):
            if open_url(tool["u"]):
                print(f"{C.GRN}باز شد ✓{C.R}")
        else:
            print(f"{C.YEL}لینک مستقیم ثبت نشده.{C.R}")
    else:
        handle_cli(tool)

def pick_from(rows, title):
    while True:
        clear()
        print(f"{C.B}{C.CYN}— {title}  ({len(rows)} مورد){C.R}\n")
        for i, t in enumerate(rows, 1):
            tag = {"search":"🔍","bot":"🤖","cli":"⌨"}.get(t["c"],"•")
            print(f" {C.GRN}{i:>2}{C.R}. {tag} {C.B}{t['n']}{C.R}")
            print(f"      {C.DIM}{t['d']}{C.R}")
        print(f"\n{C.DIM}[0] بازگشت{C.R}")
        s = input("انتخاب: ").strip()
        if s in ("", "0"):
            return
        try:
            idx = int(s) - 1
            if not (0 <= idx < len(rows)):
                raise ValueError
        except ValueError:
            print(f"{C.RED}عدد نامعتبر.{C.R}")
            input("Enter…"); continue
        show_tool(rows[idx])
        input("\nEnter برای ادامه…")

def main_menu():
    while True:
        clear()
        print(f"{C.B}{C.CYN}╔══════════════════════════════════════╗{C.R}")
        print(f"{C.B}{C.CYN}║     TG OSINT Toolkit — Termux        ║{C.R}")
        print(f"{C.B}{C.CYN}╚══════════════════════════════════════╝{C.R}\n")
        print(f"  {C.GRN}[1]{C.R} همه ابزارها      {C.DIM}({len(TOOLS)}){C.R}")
        print(f"  {C.GRN}[2]{C.R} جستجو            {C.DIM}({sum(1 for t in TOOLS if t['c']=='search')}){C.R}")
        print(f"  {C.GRN}[3]{C.R} ربات‌ها          {C.DIM}({sum(1 for t in TOOLS if t['c']=='bot')}){C.R}")
        print(f"  {C.GRN}[4]{C.R} ابزار CLI        {C.DIM}({sum(1 for t in TOOLS if t['c']=='cli')}){C.R}")
        print(f"  {C.GRN}[s]{C.R} جستجو با کلیدواژه")
        print(f"  {C.GRN}[q]{C.R} خروج\n")
        ch = input("انتخاب: ").strip().lower()
        if ch in ("q", "exit", ""):
            break
        if ch == "s":
            q = input("کلیدواژه: ").strip().lower()
            rows = [t for t in TOOLS if q in (t["n"]+t["d"]).lower()]
            if rows: pick_from(rows, f"جستجو «{q}»")
            else:
                print(f"{C.YEL}موردی نیست.{C.R}")
                input("Enter…")
        elif ch in ("1","2","3","4"):
            cat = {"1":"all","2":"search","3":"bot","4":"cli"}[ch]
            rows = [t for t in TOOLS if cat=="all" or t["c"]==cat]
            pick_from(rows, CATS[cat])
        else:
            print(f"{C.RED}گزینه نامعتبر.{C.R}")
            input("Enter…")

if __name__ == "__main__":
    try:
        main_menu()
    except KeyboardInterrupt:
        print(f"\n{C.CYN}خداحافظ 👋{C.R}")
