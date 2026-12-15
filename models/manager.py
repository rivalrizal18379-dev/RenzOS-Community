import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "ai"))
sys.path.insert(0, str(ROOT / "models"))

from engine import load_config, save_config
from scanner import scan_models

# ANSI COLORS
R = "\033[0m"
BOLD = "\033[1m"
RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
CYAN = "\033[96m"
PURPLE = "\033[95m"
GRAY = "\033[90m"

def clear():
    print("\033[2J\033[H", end="")

def title():
    print(CYAN + BOLD + """
================================
  R E N Z O S
================================
""" + R)
    print(PURPLE + "   MODEL MANAGER 2.0" + R)
    print(GRAY + "   COMMUNITY EDITION" + R)
    print("=" * 38)

def get_models():
    return [Path(m).expanduser() for m in scan_models()]

def active_model():
    return Path(load_config()["model_path"]).expanduser()

def show_models():
    models = get_models()
    active = active_model()

    print(YELLOW + BOLD + "\n  MODEL LIBRARY" + R)
    print("-" * 38)

    if not models:
        print(RED + "  No GGUF models found." + R)
        return models

    for i, model in enumerate(models, 1):
        size = model.stat().st_size / (1024 * 1024)
        status = GREEN + "[ACTIVE]" + R if model == active else GRAY + "[READY]" + R

        print(f"\n  {CYAN}{i}.{R} {BOLD}{model.name}{R}")
        print(f"     Size: {size:.1f} MB")
        print(f"     Status: {status}")

    return models

def switch_model():
    models = show_models()
    if not models:
        input("\nPress Enter...")
        return

    choice = input("\nSelect model number (0 = cancel): ")

    if choice == "0":
        return

    try:
        model = models[int(choice) - 1]
        config = load_config()
        config["model_path"] = str(model.resolve())
        save_config(config)
        print(GREEN + "\nModel switched successfully!" + R)
    except (ValueError, IndexError):
        print(RED + "\nInvalid selection." + R)

    input("\nPress Enter...")

def model_info():
    models = show_models()
    if not models:
        input("\nPress Enter...")
        return

    choice = input("\nModel number: ")

    try:
        model = models[int(choice) - 1]
        print(BLUE + BOLD + "\nMODEL INFORMATION" + R)
        print("Name:", model.name)
        print("Path:", model.resolve())
        print("Size:", round(model.stat().st_size / (1024 * 1024), 2), "MB")
        print("Format: GGUF")
        print("Active:", model == active_model())
    except (ValueError, IndexError):
        print(RED + "Invalid selection." + R)

    input("\nPress Enter...")

def delete_model():
    models = show_models()
    if not models:
        input("\nPress Enter...")
        return

    choice = input("\nModel number to remove (0 = cancel): ")

    if choice == "0":
        return

    try:
        model = models[int(choice) - 1]

        if model == active_model():
            print(RED + "\nCannot delete the active model!" + R)
            input("\nPress Enter...")
            return

        confirm = input(f"Delete {model.name}? (yes/no): ")

        if confirm.lower() == "yes":
            model.unlink()
            print(GREEN + "Model removed." + R)
        else:
            print(YELLOW + "Cancelled." + R)

    except (ValueError, IndexError):
        print(RED + "Invalid selection." + R)
    except OSError as error:
        print(RED + f"Delete failed: {error}" + R)

    input("\nPress Enter...")

def main():
    while True:
        clear()
        title()

        models = get_models()
        active = active_model()

        print(f"\n{GREEN}Installed models: {len(models)}{R}")
        print(f"{CYAN}Active: {active.name if active.name else 'None'}{R}")

        print("\n" + YELLOW + "  MAIN MENU" + R)
        print(f"  {GREEN}1.{R} Model Library")
        print(f"  {GREEN}2.{R} Switch Model")
        print(f"  {GREEN}3.{R} Model Information")
        print(f"  {GREEN}4.{R} Refresh Library")
        print(f"  {GREEN}5.{R} Remove Model")
        print(f"  {RED}0.{R} Exit")

        choice = input("\n" + PURPLE + "RENZOS > " + R)

        if choice == "1":
            show_models()
            input("\nPress Enter...")
        elif choice == "2":
            switch_model()
        elif choice == "3":
            model_info()
        elif choice == "4":
            print(GREEN + "\nLibrary refreshed!" + R)
            input("\nPress Enter...")
        elif choice == "5":
            delete_model()
        elif choice == "0":
            print(CYAN + "\nGoodbye from RenzOS!" + R)
            break
        else:
            print(RED + "\nInvalid option." + R)
            input("\nPress Enter...")

if __name__ == "__main__":
    main()

