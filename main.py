import tkinter as tk
from tkinter import ttk
import threading
import urllib.request
import time

SERVICES = {
    "Telegram": "https://telegram.org",
    "YouTube": "https://www.youtube.com",
    "Instagram": "https://www.instagram.com",
}

BG = "#10131c"
PANEL = "#191f2d"
TEXT = "#edf2ff"
MUTED = "#9aa7bd"
ACCENT = "#7c5cff"
GREEN = "#36c98f"
RED = "#ff647c"
YELLOW = "#f2bd4b"

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("WhiteList Bypass — Connection Monitor")
        self.geometry("760x520")
        self.minsize(680, 470)
        self.configure(bg=BG)
        self.status_vars = {}
        self._build()

    def _build(self):
        header = tk.Frame(self, bg=BG)
        header.pack(fill="x", padx=28, pady=(24, 10))
        tk.Label(header, text="WHITE LIST", bg=BG, fg=TEXT,
                 font=("Segoe UI", 24, "bold")).pack(anchor="w")
        tk.Label(header, text="CONNECTION MONITOR  •  WINDOWS 10 / 11",
                 bg=BG, fg=MUTED, font=("Segoe UI", 9, "bold")).pack(anchor="w", pady=(2, 0))

        note = tk.Frame(self, bg=PANEL, highlightthickness=1, highlightbackground="#2b3448")
        note.pack(fill="x", padx=28, pady=14)
        tk.Label(note, text="Диагностика доступности сервисов",
                 bg=PANEL, fg=TEXT, font=("Segoe UI", 12, "bold")).pack(anchor="w", padx=18, pady=(14, 4))
        tk.Label(note, text="Приложение проверяет HTTPS-доступность официальных сайтов. "
                 "Оно не меняет сетевые настройки и не обходит ограничения.",
                 bg=PANEL, fg=MUTED, font=("Segoe UI", 9), wraplength=650,
                 justify="left").pack(anchor="w", padx=18, pady=(0, 14))

        cards = tk.Frame(self, bg=BG)
        cards.pack(fill="x", padx=28, pady=8)
        for name in SERVICES:
            card = tk.Frame(cards, bg=PANEL, highlightthickness=1, highlightbackground="#2b3448")
            card.pack(fill="x", pady=6)
            inner = tk.Frame(card, bg=PANEL)
            inner.pack(fill="x", padx=16, pady=13)
            tk.Label(inner, text=name, bg=PANEL, fg=TEXT,
                     font=("Segoe UI", 12, "bold"), width=14, anchor="w").pack(side="left")
            var = tk.StringVar(value="Не проверено")
            self.status_vars[name] = var
            tk.Label(inner, textvariable=var, bg=PANEL, fg=MUTED,
                     font=("Segoe UI", 10)).pack(side="left", padx=8)
            tk.Label(inner, text=SERVICES[name], bg=PANEL, fg=MUTED,
                     font=("Segoe UI", 8)).pack(side="right")

        controls = tk.Frame(self, bg=BG)
        controls.pack(fill="x", padx=28, pady=(18, 8))
        self.check_btn = tk.Button(controls, text="ПРОВЕРИТЬ ПОДКЛЮЧЕНИЕ",
            command=self.check_all, bg=ACCENT, fg="white", activebackground="#6a4be0",
            activeforeground="white", relief="flat", padx=18, pady=12,
            font=("Segoe UI", 10, "bold"), cursor="hand2")
        self.check_btn.pack(side="left")
        self.summary = tk.StringVar(value="Готово к проверке")
        tk.Label(controls, textvariable=self.summary, bg=BG, fg=MUTED,
                 font=("Segoe UI", 9)).pack(side="left", padx=16)

        footer = tk.Label(self, text="WhiteList Bypass • локальная диагностика • без VPN / прокси / туннелей",
                          bg=BG, fg="#65728a", font=("Segoe UI", 8))
        footer.pack(side="bottom", pady=18)

    def check_one(self, name, url):
        start = time.time()
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "WhiteListConnectionMonitor/1.0"})
            with urllib.request.urlopen(req, timeout=8) as response:
                ms = int((time.time() - start) * 1000)
                return f"Доступен • {response.status} • {ms} мс", GREEN
        except Exception as exc:
            return f"Нет ответа • {type(exc).__name__}", RED

    def check_all(self):
        self.check_btn.config(state="disabled", text="ПРОВЕРКА...")
        self.summary.set("Проверяем официальные адреса...")
        def worker():
            results = {name: self.check_one(name, url) for name, url in SERVICES.items()}
            def update():
                ok = 0
                for name, (message, color) in results.items():
                    self.status_vars[name].set(message)
                    # Find the status label by its StringVar and update its foreground.
                    for widget in self.winfo_children():
                        pass
                    if color == GREEN:
                        ok += 1
                self.summary.set(f"Доступно: {ok} из {len(SERVICES)}")
                self.check_btn.config(state="normal", text="ПРОВЕРИТЬ ПОДКЛЮЧЕНИЕ")
            self.after(0, update)
        threading.Thread(target=worker, daemon=True).start()

if __name__ == "__main__":
    App().mainloop()
