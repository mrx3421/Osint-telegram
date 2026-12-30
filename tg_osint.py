#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
TG OSINT Toolkit — Termux CLI
Run:  python tg_osint.py
"""

import os
import shutil
import subprocess


# ─── Colors ──────────────────────────────
class C:
    R = "\033[0m"; B = "\033[1m"; DIM = "\033[2m"
    RED = "\033[31m"; GRN = "\033[32m"; YEL = "\033[33m"
    BLU = "\033[34m"; CYN = "\033[36m"


# ─── Data ────────────────────────────────
TOOLS = [
    {"n": "Telegago", "c": "search",
     "u": "https://cse.google.com/cse?cx=006368593537057042503:efxu7xprihg",
     "d": "Google CSE over t.me and telegram.me, no account needed"},
    {"n": "TelegramDB", "c": "search",
     "u": "https://telegramdb.org",
     "d": "Channels/groups, resolve ID and username (web version)"},
    {"n": "TGStat", "c": "search",
     "u": "https://tgstat.com",
     "d": "Channel analytics: member growth, reach, citation index"},
    {"n": "Telemetr.io", "c": "search",
     "u": "https://telemetr.io",
     "d": "Country/category rankings, event monitoring, API"},
    {"n": "lyzem", "c": "search",
     "u": "https://lyzem.com",
     "d": "Search posts, channels, groups, Telegraph"},
    {"n": "TGScope", "c": "search",
     "u": "https://github.com/search?q=TGScope+telegram",
     "d": "Public channel catalog with topic/language/member filters",
     "hint": "Search on GitHub or via Google by name."},
    {"n": "tgkit", "c": "search",
     "u": "https://github.com/search?q=tgkit+telegram",
     "d": "username to numeric ID, channel finder",
     "hint": "Search on GitHub."},
    {"n": "Google dork", "c": "search",
     "u": "https://www.google.com/search?q=site%3At.me+",
     "d": "site:t.me \"keyword\" — fastest path"},
    {"n": "Yandex aggregator", "c": "search",
     "u": "https://yandex.com/search/?text=site%3At.me+",
     "d": "Search across 17 archive aggregators"},
    {"n": "cybdetective archive", "c": "search",
     "u": "https://cybdetective.com/telegram",
     "d": "20+ web archive links for any t.me link"},
    {"n": "tgdb.org", "c": "search",
     "u": "https://tgdb.org",
     "d": "Groups where a user was seen, archived names"},
    {"n": "SangMata_beta_bot", "c": "bot",
     "u": "https://t.me/SangMata_beta_bot",
     "d": "User name and username history by ID"},
    {"n": "creationdatebot", "c": "bot",
     "u": "https://t.me/creationdatebot",
     "d": "Approximate account creation date"},
    {"n": "usinfobot", "c": "bot",
     "u": "https://t.me/usinfobot",
     "d": "ID to name, link, archived data"},
    {"n": "unamer_search_bot", "c": "bot",
     "u": "https://t.me/unamer_search_bot",
     "d": "Previous username owners, rename history"},
    {"n": "getchatlistbot", "c": "bot",
     "u": "https://t.me/getchatlistbot",
     "d": "Groups the user is a member of"},
    {"n": "UniversalSearchSmartBot", "c": "bot",
     "u": "https://t.me/UniversalSearchSmartBot",
     "d": "Email, old name, avatar, multiple bots at once"},
    {"n": "TelPulseBot", "c": "bot",
     "u": "https://t.me/TelPulseBot",
     "d": "Message analysis, groups, name history, gifts, stickers"},
    {"n": "starget_bot", "c": "bot",
     "u": "https://t.me/starget_bot",
     "d": "AI psychological profile: interests, age, gender"},
    {"n": "InvestigatorRobot", "c": "bot",
     "u": "https://t.me/InvestigatorRobot",
     "d": "Name and username history from external database"},
    {"n": "TGSherlock", "c": "cli", "u": "",
     "d": "Local web panel, live monitor, alerts, keyword sweeps",
     "install": "pipx install tgsherlock || pip install tgsherlock",
     "cmd": "tgsherlock"},
    {"n": "TgWitness", "c": "cli",
     "u": "https://github.com/search?q=TgWitness+telegram",
     "d": "Export and verify Telegram archive, change reports",
     "hint": "Find the GitHub repo and follow its instructions."},
    {"n": "Telepathy", "c": "cli",
     "u": "https://github.com/Cisc0-gif/Telepathy",
     "d": "Chat archive, memberlist, top poster, message map",
     "install": "git clone https://github.com/Cisc0-gif/Telepathy ~/Telepathy && cd ~/Telepathy && pip install -r requirements.txt",
     "cmd": "cd ~/Telepathy && python Telepathy.py"},
    {"n": "telegram-channel-scraper", "c": "cli",
     "u": "https://github.com/search?q=telegram-channel-scraper",
     "d": "Scrape public channels without API key from t.me/s/<channel>",
     "hint": "Find the repo and run its Python script."},
    {"n": "Group Joiner", "c": "cli",
     "u": "https://github.com/search?q=telegram+group+joiner",
     "d": "Auto-join multiple groups/channels to monitor a topic",
     "hint": "Find a suitable script on GitHub."},
    {"n": "Phone Number Checker", "c": "cli",
     "u": "https://github.com/search?q=telegram+phone+number+checker",
     "d": "Check if a phone number is linked to a Telegram account",
     "hint": "Search for a suitable script/bot."},
]

CATS = {"all": "All", "search": "Search", "bot": "Bots", "cli": "CLI Tools"}


# ─── Helpers ─────────────────────────────
def clear():
    os.system("clear" if os.name == "posix" else "cls")


def copy_text(text):
    for cmd in (["termux-clipboard-set"],
                ["xclip", "-selection", "clipboard"],
                ["pbcopy"]):
        if shutil.which(cmd[0]):
            try:
                subprocess.run(cmd, input=text.encode("utf-8"), check=True)
                return True
            except Exception:
                pass
    return False


def open_url(url):
    """Open URL with termux-open-url, xdg-open, or open."""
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
                ["am", "start", "-a", "android.intent.action.VIEW", "-d", url],
                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            return True
        except Exception:
            pass
    print(f"{C.YEL}Could not open automatically.{C.R}")
    print(f"  URL: {C.BLU}{url}{C.R}")
    if copy_text(url):
        print(f"{C.GRN}URL copied to clipboard.{C.R}")
    return False


def run_shell(cmd):
    print(f"{C.DIM}$ {cmd}{C.R}\n")
    try:
        subprocess.run(cmd, shell=True)
    except Exception as e:
        print(f"{C.RED}Error: {e}{C.R}")


def handle_cli(tool):
    cmd = tool.get("cmd")
    inst = tool.get("install")
    if not cmd:
        print(f"{C.YEL}This tool has no direct command.{C.R}")
        print(f"{tool['d']}")
        if tool.get("hint"):
            print(f"{C.DIM}Hint: {tool['hint']}{C.R}")
        if tool.get("u"):
            if input("\nOpen the link? [Y/n]: ").strip().lower() != "n":
                open_url(tool["u"])
        return

    simple = not any(x in cmd for x in ("&&", ";", "|"))
    if simple:
        prog = cmd.split()[0]
        if not shutil.which(prog):
            print(f"{C.YEL}Command \"{prog}\" not found.{C.R}")
            if inst:
                print(f"Install: {C.CYN}{inst}{C.R}")
                if input("Install now? [y/N]: ").strip().lower() == "y":
                    run_shell(inst)
                else:
                    return
            else:
                return
    run_shell(cmd)


def show_tool(tool):
    clear()
    tag = {"search": "[S]", "bot": "[B]", "cli": "[C]"}.get(tool["c"], "[?]")
    print(f"{C.B}{C.CYN}{tag} {tool['n']}{C.R}  "
          f"{C.DIM}({CATS.get(tool['c'], tool['c'])}){C.R}")
    print(f"{C.DIM}{tool['d']}{C.R}")
    if tool.get("u"):
        print(f"{C.BLU}{tool['u']}{C.R}")
    print()
    if tool["c"] in ("search", "bot"):
        if tool.get("u"):
            if open_url(tool["u"]):
                print(f"{C.GRN}Opened successfully.{C.R}")
        else:
            print(f"{C.YEL}No direct URL registered.{C.R}")
    else:
        handle_cli(tool)


def pick_from(rows, title):
    while True:
        clear()
        print(f"{C.B}{C.CYN}--- {title}  ({len(rows)} items){C.R}\n")
        for i, t in enumerate(rows, 1):
            tag = {"search": "[S]", "bot": "[B]", "cli": "[C]"}.get(t["c"], "[?]")
            print(f" {C.GRN}{i:>2}{C.R}. {tag} {C.B}{t['n']}{C.R}")
            print(f"      {C.DIM}{t['d']}{C.R}")
        print(f"\n{C.DIM}[0] Back{C.R}")
        s = input("Select: ").strip()
        if s in ("", "0"):
            return
        try:
            idx = int(s) - 1
            if not (0 <= idx < len(rows)):
                raise ValueError
        except ValueError:
            print(f"{C.RED}Invalid number.{C.R}")
            input("Press Enter...")
            continue
        show_tool(rows[idx])
        input("\nPress Enter to continue...")


def main_menu():
    while True:
        clear()
        print(f"{C.B}{C.CYN}+--------------------------------------+{C.R}")
        print(f"{C.B}{C.CYN}|     TG OSINT Toolkit — Termux        |{C.R}")
        print(f"{C.B}{C.CYN}+--------------------------------------+{C.R}\n")
        print(f"  {C.GRN}[1]{C.R} All tools        {C.DIM}({len(TOOLS)}){C.R}")
        print(f"  {C.GRN}[2]{C.R} Search engines   {C.DIM}({sum(1 for t in TOOLS if t['c']=='search')}){C.R}")
        print(f"  {C.GRN}[3]{C.R} Bots             {C.DIM}({sum(1 for t in TOOLS if t['c']=='bot')}){C.R}")
        print(f"  {C.GRN}[4]{C.R} CLI tools        {C.DIM}({sum(1 for t in TOOLS if t['c']=='cli')}){C.R}")
        print(f"  {C.GRN}[s]{C.R} Keyword search")
        print(f"  {C.GRN}[q]{C.R} Quit\n")
        ch = input("Select: ").strip().lower()
        if ch in ("q", "exit", ""):
            break
        if ch == "s":
            q = input("Keyword: ").strip().lower()
            rows = [t for t in TOOLS if q in (t["n"] + t["d"]).lower()]
            if rows:
                pick_from(rows, f"Search: \"{q}\"")
            else:
                print(f"{C.YEL}No matches.{C.R}")
                input("Press Enter...")
        elif ch in ("1", "2", "3", "4"):
            cat = {"1": "all", "2": "search", "3": "bot", "4": "cli"}[ch]
            rows = [t for t in TOOLS if cat == "all" or t["c"] == cat]
            pick_from(rows, CATS[cat])
        else:
            print(f"{C.RED}Invalid option.{C.R}")
            input("Press Enter...")


if __name__ == "__main__":
    try:
        main_menu()
    except KeyboardInterrupt:
        print(f"\n{C.CYN}Goodbye.{C.R}")
