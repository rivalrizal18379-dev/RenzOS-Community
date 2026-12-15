
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONFIG_FILE = ROOT / "config" / "settings.json"


def load_config():
    defaults = {
        "model_path": "",
        "threads": 2,
        "context": 512,
        "max_tokens": 180
    }

    CONFIG_FILE.parent.mkdir(parents=True, exist_ok=True)

    if not CONFIG_FILE.exists():
        save_config(defaults)
        return defaults

    try:
        with CONFIG_FILE.open("r") as file:
            saved = json.load(file)
        defaults.update(saved)
        return defaults
    except (json.JSONDecodeError, OSError):
        return defaults


def save_config(config):
    CONFIG_FILE.parent.mkdir(parents=True, exist_ok=True)
    with CONFIG_FILE.open("w") as file:
        json.dump(config, file, indent=4)


def clean_response(output, prompt):
    marker = "> " + prompt

    if marker in output:
        output = output.split(marker, 1)[1]

    lines = output.splitlines()
    cleaned = []

    for line in lines:
        stripped = line.strip()

        if stripped.startswith("[ Prompt:"):
            break

        if stripped == "Exiting...":
            break

        cleaned.append(line)

    return "\n".join(cleaned).strip()


def ask_renz(prompt):
    config = load_config()
    model_path = config["model_path"].strip()

    if not model_path:
        return "No AI model configured."

    model = Path(model_path).expanduser()

    if not model.is_file():
        return f"Model not found: {model}"

    command = [
        "llama-cli",
        "-m", str(model),
        "-t", str(config["threads"]),
        "-c", str(config["context"]),
        "-n", str(config["max_tokens"]),
        "--single-turn",
        "--simple-io",
        "--no-display-prompt",
        "-p", prompt
    ]

    try:
        result = subprocess.run(
            command,
            stdin=subprocess.DEVNULL,
            capture_output=True,
            text=True,
            timeout=240
        )

        if result.returncode != 0:
            return "AI engine error: " + result.stderr[-1000:]

        response = clean_response(result.stdout, prompt)

        return response or "Renz returned an empty response."

    except FileNotFoundError:
        return "llama-cli is not installed or not in PATH."

    except subprocess.TimeoutExpired:
        return "Renz took too long. Try a shorter prompt."

    except Exception as error:
        return f"Unexpected error: {error}"

