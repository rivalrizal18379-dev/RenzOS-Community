import os

MODEL_DIR = os.path.expanduser("~/renz/models")

def scan_models():
    models = []

    if not os.path.isdir(MODEL_DIR):
        return models

    for root, dirs, files in os.walk(MODEL_DIR):
        for file in files:
            if file.lower().endswith(".gguf"):
                models.append(os.path.join(root, file))

    return models

if __name__ == "__main__":
    found = scan_models()

    print("=== RenzOS Model Library ===")

    if not found:
        print("No GGUF models found.")
    else:
        for i, model in enumerate(found, 1):
            size = os.path.getsize(model) / (1024 * 1024)
            print(f"{i}. {os.path.basename(model)}")
            print(f"   Size: {size:.1f} MB")
            print(f"   Path: {model}")
