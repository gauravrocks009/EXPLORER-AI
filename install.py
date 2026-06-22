"""
install.py  –  Adds / removes "Ask ChatGPT" from Windows right-click menu.
No admin required (writes to HKCU).
"""

import os, sys, winreg, subprocess, shutil
from pathlib import Path

APP_NAME    = "AskChatGPT"
MENU_LABEL  = "⬡ Ask ChatGPT…"
INSTALL_DIR = Path(os.environ.get("LOCALAPPDATA", "C:\\Users\\Public")) / "AskChatGPT"
HANDLER     = "chatgpt_handler.py"


def find_pythonw() -> str:
    py = shutil.which("pythonw") or shutil.which("python")
    if not py:
        raise RuntimeError("Python not found in PATH.")
    pw = Path(py).parent / "pythonw.exe"
    return str(pw) if pw.exists() else py


def install():
    print("Installing Ask ChatGPT context menu…")

    INSTALL_DIR.mkdir(parents=True, exist_ok=True)
    src = Path(__file__).parent / HANDLER
    dst = INSTALL_DIR / HANDLER
    shutil.copy2(src, dst)
    print(f"  Copied handler → {dst}")

    # install pyautogui (needed for auto-paste)
    print("  Installing dependencies (pyautogui)…")
    subprocess.check_call([sys.executable, "-m", "pip", "install",
                           "pyautogui", "--quiet"])
    print("  Done.")

    pythonw = find_pythonw()
    command = f'"{pythonw}" "{dst}" "%1"'

    key_path = rf"Software\Classes\*\shell\{APP_NAME}"
    cmd_path = key_path + r"\command"

    with winreg.CreateKey(winreg.HKEY_CURRENT_USER, key_path) as k:
        winreg.SetValueEx(k, "",     0, winreg.REG_SZ, MENU_LABEL)
        winreg.SetValueEx(k, "Icon", 0, winreg.REG_SZ,
                          r"C:\Windows\System32\shell32.dll,14")

    with winreg.CreateKey(winreg.HKEY_CURRENT_USER, cmd_path) as k:
        winreg.SetValueEx(k, "", 0, winreg.REG_SZ, command)

    print(f"  Registry key written: HKCU\\{key_path}")
    print()
    print("✅  Done! Right-click any file → '⬡ Ask ChatGPT…'")


def uninstall():
    print("Removing Ask ChatGPT context menu…")
    key_path = rf"Software\Classes\*\shell\{APP_NAME}"
    try:
        winreg.DeleteKey(winreg.HKEY_CURRENT_USER, key_path + r"\command")
        winreg.DeleteKey(winreg.HKEY_CURRENT_USER, key_path)
        print("  Registry keys removed.")
    except FileNotFoundError:
        print("  Already removed.")
    if INSTALL_DIR.exists():
        shutil.rmtree(INSTALL_DIR)
        print(f"  Removed {INSTALL_DIR}")
    print("✅  Uninstalled.")


if __name__ == "__main__":
    if sys.platform != "win32":
        print("Windows only.")
        sys.exit(1)
    mode = sys.argv[1].lower() if len(sys.argv) > 1 else "install"
    if mode == "uninstall":
        uninstall()
    else:
        install()
