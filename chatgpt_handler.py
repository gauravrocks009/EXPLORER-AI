"""
ChatGPT Windows Context Menu Handler  v6
- Uses PowerShell to copy actual file to clipboard (guaranteed to work)
- No text path — real file object like Explorer Ctrl+C
- Glass UI, instant send
"""

import sys, os, webbrowser, threading, time, subprocess
import tkinter as tk
from tkinter import scrolledtext

WINDOW_TITLE = "Ask ChatGPT"
BG_COLOR = "#0f0f0f"
GLASS    = "#1a1a1a"
ACCENT   = "#10A37F"
ACCENT2  = "#0d8f6e"
FG       = "#f0f0f0"
FG_DIM   = "#888888"
BORDER   = "#2a2a2a"
FONT_TITLE  = ("Segoe UI", 14, "bold")
FONT_SUB    = ("Segoe UI", 9)
FONT_PROMPT = ("Segoe UI", 11)


# ── Copy actual file to clipboard via PowerShell ──────────────────────────────
# This is EXACTLY what Windows Explorer does when you press Ctrl+C on a file.
# PowerShell's Set-Clipboard -Path copies the file object, not its path string.
def copy_file_to_clipboard(file_path: str) -> bool:
    abs_path = os.path.abspath(file_path)
    # PowerShell one-liner: copies the file as a file object (CF_HDROP binary)
    ps_cmd = f'Set-Clipboard -Path "{abs_path}"'
    result = subprocess.run(
        ["powershell", "-NoProfile", "-NonInteractive", "-Command", ps_cmd],
        capture_output=True
    )
    return result.returncode == 0


# ── Auto paste file + type prompt ─────────────────────────────────────────────
def auto_send(prompt: str, status_cb):
    try:
        import pyautogui
    except ImportError:
        status_cb("⚠ pip install pyautogui")
        return

    pyautogui.FAILSAFE = False
    sw, sh = pyautogui.size()

    # Wait for ChatGPT tab to fully load
    time.sleep(2.5)

    # Click the input box (bottom centre of screen)
    pyautogui.click(sw // 2, sh - 110)
    time.sleep(0.4)

    # Paste the file (attaches it like drag & drop)
    pyautogui.hotkey("ctrl", "v")
    time.sleep(1.0)   # wait for upload to register

    # Type the prompt character by character (supports Unicode)
    import pyperclip
    pyperclip.copy(prompt)
    pyautogui.hotkey("ctrl", "v")   # paste prompt text
    time.sleep(0.3)

    pyautogui.press("enter")
    status_cb("✓ Sent!")


# ── GUI ───────────────────────────────────────────────────────────────────────
class ChatGPTWindow:
    def __init__(self, file_path: str):
        self.file_path = file_path
        self._build_ui()

    def _build_ui(self):
        self.root = tk.Tk()
        self.root.title(WINDOW_TITLE)
        self.root.overrideredirect(True)
        self.root.attributes("-alpha", 0.95, "-topmost", True)
        self.root.configure(bg=BG_COLOR)

        W, H = 580, 300
        sw, sh = self.root.winfo_screenwidth(), self.root.winfo_screenheight()
        self.root.geometry(f"{W}x{H}+{(sw-W)//2}+{(sh-H)//2}")
        self._dx = self._dy = 0

        outer = tk.Frame(self.root, bg=BORDER, padx=1, pady=1)
        outer.pack(fill="both", expand=True)
        main = tk.Frame(outer, bg=BG_COLOR)
        main.pack(fill="both", expand=True)

        # top bar
        top = tk.Frame(main, bg=GLASS, height=42)
        top.pack(fill="x"); top.pack_propagate(False)
        top.bind("<ButtonPress-1>", lambda e: setattr(self, '_dx', e.x_root - self.root.winfo_x()) or setattr(self, '_dy', e.y_root - self.root.winfo_y()))
        top.bind("<B1-Motion>",     lambda e: self.root.geometry(f"+{e.x_root-self._dx}+{e.y_root-self._dy}"))

        tk.Label(top, text="●", font=("Segoe UI",10), bg=GLASS, fg=ACCENT).pack(side="left", padx=(14,4), pady=10)
        tk.Label(top, text="Ask ChatGPT", font=FONT_TITLE, bg=GLASS, fg=FG).pack(side="left", padx=2)
        tk.Label(top, text=f"›  {os.path.basename(self.file_path)}", font=FONT_SUB, bg=GLASS, fg=FG_DIM).pack(side="left", padx=6)

        x = tk.Label(top, text="✕", font=("Segoe UI",12), bg=GLASS, fg=FG_DIM, cursor="hand2")
        x.pack(side="right", padx=14)
        x.bind("<Button-1>", lambda e: self.root.destroy())
        x.bind("<Enter>", lambda e: x.config(fg="white"))
        x.bind("<Leave>", lambda e: x.config(fg=FG_DIM))

        tk.Frame(main, bg=ACCENT, height=1).pack(fill="x")

        mid = tk.Frame(main, bg=BG_COLOR, padx=20, pady=14)
        mid.pack(fill="both", expand=True)
        tk.Label(mid, text="What do you want ChatGPT to do?", font=FONT_SUB, bg=BG_COLOR, fg=FG_DIM, anchor="w").pack(fill="x", pady=(0,6))

        pf = tk.Frame(mid, bg=BORDER, padx=1, pady=1)
        pf.pack(fill="both", expand=True)
        self.entry = scrolledtext.ScrolledText(pf, height=5, font=FONT_PROMPT, bg=GLASS, fg=FG,
            insertbackground=ACCENT, relief="flat", padx=12, pady=10, wrap="word", bd=0)
        self.entry.pack(fill="both", expand=True)
        self.entry.focus_set()
        self.entry.bind("<Return>", lambda e: self._send() or "break" if not (e.state & 1) else None)

        self._ph = "Type your question… (Enter to send)"
        self.entry.insert("1.0", self._ph); self.entry.config(fg=FG_DIM)
        self.entry.bind("<FocusIn>",  lambda e: (self.entry.delete("1.0","end"), self.entry.config(fg=FG)) if self.entry.get("1.0","end").strip()==self._ph else None)
        self.entry.bind("<FocusOut>", lambda e: (self.entry.insert("1.0",self._ph), self.entry.config(fg=FG_DIM)) if not self.entry.get("1.0","end").strip() else None)

        bot = tk.Frame(main, bg=GLASS, height=46)
        bot.pack(fill="x"); bot.pack_propagate(False)

        self.status = tk.Label(bot, text="File will be attached automatically", font=FONT_SUB, bg=GLASS, fg=FG_DIM)
        self.status.pack(side="left", padx=16)

        self.btn = tk.Button(bot, text="Send  ↵", font=("Segoe UI",10,"bold"),
            bg=ACCENT, fg="white", activebackground=ACCENT2,
            relief="flat", padx=20, cursor="hand2", bd=0, highlightthickness=0,
            command=self._send)
        self.btn.pack(side="right", padx=14, pady=8, ipady=4)

        self.root.mainloop()

    def _set_status(self, msg):
        try: self.status.config(text=msg); self.root.update_idletasks()
        except: pass

    def _send(self):
        prompt = self.entry.get("1.0","end").strip()
        if not prompt or prompt == self._ph:
            self._set_status("⚠ Type a question first"); return

        self.btn.configure(state="disabled", text="Sending…")
        self._set_status("Copying file…")

        def go():
            ok = copy_file_to_clipboard(self.file_path)
            if not ok:
                self._set_status("⚠ Could not copy file"); return
            self._set_status("Opening ChatGPT…")
            webbrowser.open("https://chatgpt.com/")
            self.root.after(0, self.root.iconify)
            auto_send(prompt, self._set_status)
            self.root.after(2000, self.root.destroy)

        threading.Thread(target=go, daemon=True).start()


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: chatgpt_handler.py <file_path>"); sys.exit(1)

    for pkg, imp in [("pyautogui","pyautogui"),("pyperclip","pyperclip")]:
        try: __import__(imp)
        except ImportError:
            subprocess.call([sys.executable,"-m","pip","install",pkg,"-q"],
                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    ChatGPTWindow(sys.argv[1])
