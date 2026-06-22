# EXPLORER-AI
Add ChatGPT, Claude, and Gemini to the Windows File Explorer context menu. Right-click any file and instantly ask AI with a custom prompt.

EXPLORER-AI
Bring AI directly into Windows File Explorer.

EXPLORER-AI adds an AI-powered context menu to Windows, allowing you to right-click any file and instantly send it to your favorite AI assistant with a custom prompt.
Features
One-Click AI Access

Right-click any file and send it directly to an AI assistant without manually opening websites, uploading files, or copying prompts.
Multi-AI Support , Choose between:
ChatGPT
Claude
Gemini

## Requirements

| | |
|---|---|
| Windows 10 / 11 | 64-bit |
| Python 3.10+ |
| Browser | Any (Chrome, Edge, Firefox) |

---

## Install (one step)

Double-click **`INSTALL.bat`**

That's it. No API key needed.

---
## Supported files

| Type | What gets sent |
|---|---|
| `.txt .py .js .md .csv .json` etc | Full text (up to 15,000 chars) |
| `.png .jpg .gif` etc | Filename note (upload image manually) |
| Any other | Best-effort text extraction |

---

## Uninstall

Double-click `INSTALL.bat` and type `uninstall`, or run:
```cmd
python install.py uninstall
```

The last selected AI provider is automatically remembered and becomes the default for future requests. Switch providers directly from the popup menu.

Beautiful Native Experience
Modern glass-inspired interface
Lightweight and fast
Designed to feel like a native Windows feature
Seamlessly integrates with File Explorer
Automatic Workflow
Right-click any file
Select your AI assistant
Type your prompt
Press Enter

The selected file is attached automatically and sent to your chosen AI assistant.

No API Keys
Works with the official web interfaces.
No Browser Extensions
No additional browser setup required.
No Administrator Rights Required
Installs per-user and integrates directly into Windows Explorer.


Why?
Current workflow:
Open AI website → Upload file → Wait → Type prompt → Submit

AskChatGPT workflow:
Right Click → Ask AI

The goal of AskChatGPT is simple:

Make AI feel like a built-in operating system feature rather than a website you have to open. AI should be available anywhere a file exists.
