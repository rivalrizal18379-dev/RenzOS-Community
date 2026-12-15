import os
import sys
import time
import shutil
import platform
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from ai.chat import start_chat

# COLORS
R = "\033[0m"
B = "\033[1m"
RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
PURPLE = "\033[95m"
CYAN = "\033[96m"
WHITE = "\033[97m"

def rainbow(text):
    colors = [RED, YELLOW, GREEN, CYAN, BLUE, PURPLE]
    return "".join(colors[i % len(colors)] + char
                   for i, char in enumerate(text)) + R

def clear():
    os.system("clear")

def loading():
    print()
    print(CYAN + "  Initializing RenzOS..." + R)
    for i in range(21):
        bar = "█" * i + "░" * (20-i)
        print(f"\r  {GREEN}[{bar}]{R} {i*5}%", end="", flush=True)
        time.sleep(0.035)
    print("\n")

def banner():
    clear()
    print(rainbow(r"""
  ██████╗ ███████╗███╗   ██╗███████╗
  ██╔══██╗██╔════╝████╗  ██║╚══███╔╝
  ██████╔╝█████╗  ██╔██╗ ██║  ███╔╝
  ██╔══██╗██╔══╝  ██║╚██╗██║ ███╔╝
  ██║  ██║███████╗██║ ╚████║███████╗
  ╚═╝  ╚═╝╚══════╝╚═╝  ╚═══╝╚══════╝
"""))
    print(PURPLE + B + "          ULTIMATE COMMUNITY EDITION" + R)
    print(CYAN + "          YOUR AI. YOUR SYSTEM." + R)
    print("=" * 48)
    print(GREEN + "  ● SYSTEM READY" + R)
    print(YELLOW + "  Android / Termux Environment" + R)
    print("=" * 48)

def model_name():
    try:
        from engine import load_config
    except ImportError:
        sys.path.insert(0, str(ROOT / "ai"))
        from engine import load_config

    config = load_config()
    path = Path(config["model_path"]).expanduser()
    return path.name if path.is_file() else "No model"

def system_info():
    banner()
    print(CYAN + B + "\n  SYSTEM INFORMATION" + R)
    print("-" * 48)
    print("  OS:", platform.system())
    print("  Python:", platform.python_version())
    print("  Architecture:", platform.machine())
    print("  Terminal:", os.environ.get("TERM", "Unknown"))
    print("  Active model:", model_name())

    total, used, free = shutil.disk_usage(ROOT)
    print("  Project storage free:", round(free / (1024**3), 2), "GB")
    input("\n  Press Enter to return...")

def settings():
    while True:
        banner()
        print(CYAN + B + "\n  SYSTEM SETTINGS" + R)

        print("  1. View AI configuration")
        print("  2. Return")

        choice = input("\n  RENZOS > ").strip()

        if choice == "1":
            config_path = ROOT / "config" / "settings.json"
            print("\n" + YELLOW + config_path.read_text() + R)
            input("\nPress Enter...")
        elif choice == "2":
            return
        else:
            print(RED + "Invalid option!" + R)
            time.sleep(1)

def model_manager():
    os.system(f'"{sys.executable}" "{ROOT}/models/manager.py"')
    input("\nPress Enter to return...")

def menu():
    loading()

    while True:
        banner()

        print("\n" + CYAN + B + "  MAIN MENU" + R)
        print(GREEN + "  [1]" + R + "  AI Chat")
        print(BLUE + "  [2]" + R + "  Model Manager")
        print(PURPLE + "  [3]" + R + "  Settings")
        print(YELLOW + "  [4]" + R + "  System Information")
        print(RED + "  [0]" + R + "  Shutdown RenzOS")

        choice = input("\n" + rainbow("  RENZOS > ")).strip()

        if choice == "1":
            start_chat()
            input("\nPress Enter to return...")
        elif choice == "2":
            model_manager()
        elif choice == "3":
            settings()
        elif choice == "4":
            system_info()
        elif choice == "0":
            print(PURPLE + "\n  RenzOS shutting down..." + R)
            break
        else:
            print(RED + "\n  Invalid selection!" + R)
            time.sleep(1)

if __name__ == "__main__":
    try:
        menu()
    except KeyboardInterrupt:
        print("\n" + PURPLE + "RenzOS stopped." + R)
