#!/usr/bin/env python3
"""
Auto Clicker — Click a selected screen position every N minutes.
Requirements: pip install pyautogui pynput
"""

import tkinter as tk
from tkinter import ttk, messagebox
import pyautogui
import threading
import time


class AutoClicker:
    def __init__(self, root):
        self.root = root
        self.root.title("Auto Clicker")
        self.root.resizable(False, False)
        self.root.configure(bg="#0d1117")

        self.target_x = None
        self.target_y = None
        self.running = False
        self.click_thread = None
        self.interval_minutes = tk.DoubleVar(value=5.0)
        self.click_count = tk.IntVar(value=0)
        self.status_text = tk.StringVar(value="Idle — no target set")

        self._build_ui()

    def _build_ui(self):
        PAD = 16
        BG = "#0d1117"
        CARD = "#161b22"
        ACCENT = "#00ff88"
        TEXT = "#e6edf3"
        MUTED = "#8b949e"
        FONT = ("Consolas", 10)

        # Title
        tk.Label(self.root, text="⚡ AUTO CLICKER", bg=BG, fg=ACCENT,
                 font=("Consolas", 14, "bold")).pack(pady=(PAD, 4))
        tk.Label(self.root, text="Click a target on screen automatically",
                 bg=BG, fg=MUTED, font=FONT).pack(pady=(0, PAD))

        # ── Target position card ──
        card = tk.Frame(self.root, bg=CARD, bd=0)
        card.pack(fill="x", padx=PAD, pady=4)

        tk.Label(card, text="TARGET POSITION", bg=CARD, fg=ACCENT,
                 font=("Consolas", 8, "bold")).pack(anchor="w", padx=12, pady=(10, 2))

        pos_frame = tk.Frame(card, bg=CARD)
        pos_frame.pack(fill="x", padx=12, pady=(0, 8))

        self.pos_label = tk.Label(pos_frame, text="X: —    Y: —",
                                  bg=CARD, fg=TEXT, font=("Consolas", 12))
        self.pos_label.pack(side="left")

        tk.Button(pos_frame, text="📍 Pick Position (3s)",
                  bg="#21262d", fg=TEXT, font=FONT,
                  relief="flat", padx=10, cursor="hand2",
                  command=self.pick_position).pack(side="right")

        # ── Interval card ──
        card2 = tk.Frame(self.root, bg=CARD, bd=0)
        card2.pack(fill="x", padx=PAD, pady=4)

        tk.Label(card2, text="INTERVAL (minutes)", bg=CARD, fg=ACCENT,
                 font=("Consolas", 8, "bold")).pack(anchor="w", padx=12, pady=(10, 2))

        intv_frame = tk.Frame(card2, bg=CARD)
        intv_frame.pack(fill="x", padx=12, pady=(0, 10))

        self.interval_spin = tk.Spinbox(
            intv_frame, from_=0.1, to=60.0, increment=0.5,
            textvariable=self.interval_minutes,
            format="%.1f", width=6,
            bg="#21262d", fg=TEXT, font=("Consolas", 12),
            buttonbackground="#21262d", relief="flat",
            insertbackground=TEXT
        )
        self.interval_spin.pack(side="left")
        tk.Label(intv_frame, text="min  (0.1 – 60)", bg=CARD, fg=MUTED,
                 font=FONT).pack(side="left", padx=8)

        # Preset buttons
        for label, val in [("30s", 0.5), ("1m", 1.0), ("5m", 5.0), ("10m", 10.0)]:
            tk.Button(intv_frame, text=label, bg="#21262d", fg=MUTED,
                      font=("Consolas", 9), relief="flat", padx=6, cursor="hand2",
                      command=lambda v=val: self.interval_minutes.set(v)
                      ).pack(side="left", padx=2)

        # ── Stats card ──
        card3 = tk.Frame(self.root, bg=CARD)
        card3.pack(fill="x", padx=PAD, pady=4)

        stats_row = tk.Frame(card3, bg=CARD)
        stats_row.pack(fill="x", padx=12, pady=10)

        tk.Label(stats_row, text="Clicks sent:", bg=CARD, fg=MUTED, font=FONT).pack(side="left")
        tk.Label(stats_row, textvariable=self.click_count, bg=CARD, fg=ACCENT,
                 font=("Consolas", 11, "bold")).pack(side="left", padx=6)

        # Status label
        self.status_lbl = tk.Label(self.root, textvariable=self.status_text,
                                   bg=BG, fg=MUTED, font=FONT, wraplength=340)
        self.status_lbl.pack(pady=(6, 4))

        # Progress bar (countdown)
        self.progress = ttk.Progressbar(self.root, length=340, mode="determinate")
        self.progress.pack(padx=PAD, pady=4)

        # ── Control buttons ──
        btn_frame = tk.Frame(self.root, bg=BG)
        btn_frame.pack(pady=PAD)

        self.start_btn = tk.Button(btn_frame, text="▶  START",
                                   bg=ACCENT, fg="#0d1117",
                                   font=("Consolas", 11, "bold"),
                                   relief="flat", padx=20, pady=8,
                                   cursor="hand2", command=self.toggle)
        self.start_btn.pack(side="left", padx=6)

        tk.Button(btn_frame, text="✖  Reset",
                  bg="#21262d", fg=MUTED,
                  font=FONT, relief="flat", padx=14, pady=8,
                  cursor="hand2", command=self.reset).pack(side="left", padx=6)

        # Hotkey hint
        tk.Label(self.root, text="Tip: Move mouse to corner (0,0) to emergency-stop pyautogui",
                 bg=BG, fg="#3d444d", font=("Consolas", 8)).pack(pady=(0, PAD))

        self.root.geometry("380x480")

    # ── Pick position ──
    def pick_position(self):
        self.status_text.set("Move your mouse to the target… capturing in 3s")
        self.root.after(3000, self._capture_position)

    def _capture_position(self):
        x, y = pyautogui.position()
        self.target_x, self.target_y = x, y
        self.pos_label.config(text=f"X: {x}    Y: {y}")
        self.status_text.set(f"Target set → ({x}, {y})")

    # ── Start / Stop toggle ──
    def toggle(self):
        if self.running:
            self.stop()
        else:
            self.start()

    def start(self):
        if self.target_x is None:
            messagebox.showwarning("No target", "Pick a target position first!")
            return
        interval = self.interval_minutes.get()
        if interval <= 0:
            messagebox.showwarning("Invalid interval", "Interval must be > 0")
            return

        self.running = True
        self.start_btn.config(text="■  STOP", bg="#ff4757")
        self.status_text.set(f"Running — clicking every {interval:.1f} min")
        self.click_thread = threading.Thread(target=self._click_loop, daemon=True)
        self.click_thread.start()

    def stop(self):
        self.running = False
        self.start_btn.config(text="▶  START", bg="#00ff88")
        self.status_text.set("Stopped")
        self.progress["value"] = 0

    def reset(self):
        self.stop()
        self.target_x = self.target_y = None
        self.pos_label.config(text="X: —    Y: —")
        self.click_count.set(0)
        self.status_text.set("Idle — no target set")

    # ── Click loop (runs in background thread) ──
    def _click_loop(self):
        interval_sec = self.interval_minutes.get() * 60
        while self.running:
            # Countdown with progress bar update
            start = time.time()
            while self.running:
                elapsed = time.time() - start
                remaining = interval_sec - elapsed
                if remaining <= 0:
                    break
                pct = (elapsed / interval_sec) * 100
                mins, secs = divmod(int(remaining), 60)
                self.root.after(0, self._update_progress, pct,
                                f"Next click in {mins:02d}:{secs:02d}")
                time.sleep(0.5)

            if not self.running:
                break

            # Perform click
            try:
                pyautogui.click(self.target_x, self.target_y)
                new_count = self.click_count.get() + 1
                self.root.after(0, self.click_count.set, new_count)
                self.root.after(0, self.status_text.set,
                                f"✓ Clicked ({self.target_x}, {self.target_y}) — #{new_count}")
            except pyautogui.FailSafeException:
                self.root.after(0, self.stop)
                self.root.after(0, messagebox.showinfo, "Stopped",
                                "FailSafe triggered (mouse moved to corner).")
                break

    def _update_progress(self, value, status):
        self.progress["value"] = value
        self.status_text.set(status)


# ── Entry point ──
def main():
    try:
        import pyautogui
    except ImportError:
        print("Missing dependency. Run:  pip install pyautogui")
        return

    # Disable pyautogui's pause between actions for snappy clicks
    pyautogui.PAUSE = 0.05

    root = tk.Tk()
    app = AutoClicker(root)
    root.mainloop()


if __name__ == "__main__":
    main()
