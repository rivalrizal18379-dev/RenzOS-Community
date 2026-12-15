# RenzOS-Community
A lightweight local AI model management platform supporting GGUF models, model switching, and local AI chat.
RENZOS COMMUNITY EDITION

ABOUT

RenzOS Community Edition is an experimental local AI model management platform.

It allows users to run and switch between different compatible AI models instead of being restricted to one specific model.

RenzOS is NOT an AI model itself.

It is a platform that connects users to their selected local AI models.

RenzOS and Renz AI are two separate projects.

MAIN FEATURES

1. AI Chat
   Chat with your currently selected local AI model.

2. Model Manager
   Detect, switch, inspect, and remove GGUF models.

3. Settings
   View your current AI configuration.

4. System Information
   Display system and storage information.

5. Colorful Terminal Interface
   Navigate RenzOS through its terminal dashboard.

HOW TO USE

REQUIREMENTS:

- Python 3
- llama.cpp (llama-cli)
- At least one compatible GGUF model
- Android with Termux or a compatible Linux environment

INSTALLATION:

1. Download or clone the repository.
2. Open the RenzOS-Community folder.
3. Place your GGUF models inside ~/renz/models/.
4. Configure config/settings.json.
5. Make sure llama-cli is installed and available in PATH.

STARTING RENZOS:

Run:

python main.py

MAIN MENU:

1 = AI Chat
2 = Model Manager
3 = Settings
4 = System Information
0 = Shutdown RenzOS

AI CHAT:

Select option 1 to start chatting.

Type /exit to return to the main menu.

MODEL MANAGER:

Select option 2 to manage your installed models.

You can:

- View detected models.
- Switch active models.
- View model information.
- Refresh the model library.
- Remove inactive models.

IMPORTANT

RenzOS currently supports GGUF models through llama.cpp.

Model performance depends on the selected model and the device.

RenzOS does not force models to use the Renz identity.

Each AI model can retain its own identity and behavior.

PROJECT STATUS

Experimental development version.

Some features are still planned and have not yet been implemented.

RENZOS COMMUNITY EDITION
Your AI. Your System. Your Choice.
