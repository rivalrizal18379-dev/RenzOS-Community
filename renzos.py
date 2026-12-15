
import os
from ai.chat import start_chat

VERSION = "1.6"

C = {
    "reset": "\033[0m",
    "cyan": "\033[96m",
    "blue": "\033[94m",
    "purple": "\033[95m",
    "green": "\033[92m",
    "yellow": "\033[93m",
    "red": "\033[91m",
    "white": "\033[97m",
    "gray": "\033[90m",
    "bold": "\033[1m"
}

def color(name, text):
    return C[name] + str(text) + C["reset"]

def clear():
    os.system("clear")

def line():
    print(color("cyan", "━" * 42))

def header():
    clear()
    print()
    line()
    print(color("cyan", "       ██████╗ ███████╗███╗   ██╗"))
    print(color("blue", "       ██╔══██╗██╔════╝████╗  ██║"))
    print(color("purple", "       ██████╔╝█████╗  ██╔██╗ ██║"))
    print(color("blue", "       ██╔══██╗██╔══╝  ██║╚██╗██║"))
    print(color("cyan", "       ██║  ██║███████╗██║ ╚████║"))
    print(color("cyan", "       ╚═╝  ╚═╝╚══════╝╚═╝  ╚═══╝"))
    line()
    print(color("white", "       R E N Z O S  COMMUNITY"))
    print(color("purple", f"              VERSION {VERSION}"))
    line()
    print(color("gray", "       LOCAL AI  •  ANDROID  •  PYTHON"))
    print()

def calculator():
    print(color("purple", "\n  ◈ CALCULATOR"))
    print(color("gray", "  Type /exit to return."))

    while True:
        expression = input(color("cyan", "\n  CALC > ")).strip()

        if expression.lower() == "/exit":
            break

        try:
            allowed = "0123456789+-*/(). %"
            if not expression or any(c not in allowed for c in expression):
                print(color("red", "  Invalid expression."))
                continue

            result = eval(expression, {"__builtins__": {}}, {})
            print(color("green", f"  RESULT > {result}"))

        except Exception:
            print(color("red", "  Calculation error."))

def about():
    print()
    line()
    print(color("cyan", "  ABOUT RENZOS"))
    print(color("white", "  RenzOS Community Edition"))
    print(color("purple", f"  Version {VERSION}"))
    print(color("gray", "  An open-source local AI environment."))
    line()

def desktop():
    while True:
        header()

        print(color("cyan", "  ◈ MAIN MENU"))
        print()
        print(color("blue", "  [1] ") + color("white", "AI Assistant"))
        print(color("blue", "  [2] ") + color("white", "Calculator"))
        print(color("blue", "  [3] ") + color("gray", "Coding Mode"))
        print(color("blue", "  [4] ") + color("gray", "Settings"))
        print(color("blue", "  [5] ") + color("white", "About"))
        print(color("red", "  [0] ") + color("white", "Exit"))
        print()
        line()

        choice = input(color("cyan", "\n  RENZOS >> ")).strip()

        if choice == "1":
            start_chat()
        elif choice == "2":
            calculator()
        elif choice == "3":
            print(color("yellow", "\n  Coding Mode coming soon!"))
        elif choice == "4":
            print(color("yellow", "\n  Settings coming soon!"))
        elif choice == "5":
            about()
        elif choice == "0":
            print(color("purple", "\n  Shutting down RenzOS..."))
            break
        else:
            print(color("red", "\n  Invalid option."))

        input(color("gray", "\n  Press ENTER to continue..."))

if __name__ == "__main__":
    try:
        desktop()
    except KeyboardInterrupt:
        print(color("purple", "\n  RenzOS closed."))

