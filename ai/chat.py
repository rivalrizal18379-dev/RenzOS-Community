
from ai.engine import ask_renz

CYAN = "\033[96m"
GREEN = "\033[92m"
PURPLE = "\033[95m"
GRAY = "\033[90m"
RESET = "\033[0m"
BOLD = "\033[1m"

def start_chat():
    print(f"\n{CYAN}{'━' * 42}{RESET}")
    print(f"{BOLD}{PURPLE}             RENZ AI CHAT{RESET}")
    print(f"{GRAY}          RenzOS Community v1.6{RESET}")
    print(f"{CYAN}{'━' * 42}{RESET}")
    print(f"{GRAY}  Type /exit to return to the menu.{RESET}\n")

    while True:
        try:
            prompt = input(f"{GREEN}{BOLD}  YOU  > {RESET}").strip()

            if prompt.lower() == "/exit":
                print(f"\n{PURPLE}  Renz > See you later!{RESET}")
                break

            if not prompt:
                continue

            print(f"\n{GRAY}  Renz is thinking...{RESET}\n")
            response = ask_renz(prompt)

            print(f"{CYAN}{BOLD}  RENZ >{RESET} {response}\n")

        except (KeyboardInterrupt, EOFError):
            print(f"\n{PURPLE}  Leaving chat...{RESET}")
            break


if __name__ == "__main__":
    start_chat()

