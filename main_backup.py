import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from ai.chat import start_chat

CYAN = "\033[96m"
GREEN = "\033[92m"
PURPLE = "\033[95m"
YELLOW = "\033[93m"
RED = "\033[91m"
RESET = "\033[0m"
BOLD = "\033[1m"

def banner():
    os.system("clear")
    print(CYAN + BOLD + """
========================================
             R E N Z O S
========================================
""" + RESET)
    print(PURPLE + "       COMMUNITY EDITION v1.6" + RESET)
    print(YELLOW + "       YOUR AI. YOUR SYSTEM." + RESET)

def menu():
    while True:
        banner()
        print("\n" + GREEN + "  1." + RESET + " Start Renz AI Chat")
        print(GREEN + "  2." + RESET + " Model Manager")
        print(GREEN + "  3." + RESET + " Exit")

        choice = input("\nRENZOS > ").strip()

        if choice == "1":
            start_chat()
            input("\nPress Enter to return...")
        elif choice == "2":
            os.system(f'"{sys.executable}" "{ROOT}/models/manager.py"')
            input("\nPress Enter to return...")
        elif choice == "3":
            print(PURPLE + "\nGoodbye!" + RESET)
            break
        else:
            print(RED + "Invalid option!" + RESET)
            input("\nPress Enter...")

if __name__ == "__main__":
    menu()
