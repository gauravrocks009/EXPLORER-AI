# ⬡ Ask ChatGPT — Windows Context Menu Extension

Right-click **any file** → **"⬡ Ask ChatGPT…"**

Type your question, click **Open in ChatGPT** — your prompt + file content is
**copied to clipboard** and ChatGPT opens in your browser. Just press **Ctrl+V**
and send. No API key. No cost.

---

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

## How it works

1. Right-click any file → **"⬡ Ask ChatGPT…"**
2. A small window opens — type your question
3. Press **Enter** or click **Open in ChatGPT**
4. Your prompt + file content is copied to clipboard
5. ChatGPT opens in your browser
6. Press **Ctrl + V** → Enter → done!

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
