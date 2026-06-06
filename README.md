# ⚡ Auto Clicker

> A lightweight Python GUI tool that automatically clicks a selected screen position at a custom interval — from 30 seconds to 60 minutes.

![Python](https://img.shields.io/badge/Python-3.7%2B-blue?style=flat-square&logo=python)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)

---

## 📸 Screenshot

```
┌─────────────────────────────────────────┐
│  ⚡ AUTO CLICKER                         │
│  Click a target on screen automatically │
│                                         │
│  TARGET POSITION                        │
│  X: 923    Y: 541        📍 Pick (3s)  │
│                                         │
│  INTERVAL (minutes)                     │
│  5.0  min   [30s] [1m] [5m] [10m]      │
│                                         │
│  Clicks sent:  12                       │
│  Next click in 04:22                    │
│  ████████████░░░░░░░░  65%              │
│                                         │
│       [ ▶ START ]   [ ✖ Reset ]         │
└─────────────────────────────────────────┘
```

---

## ✨ Features

- **Point-and-capture targeting** — hover over any screen location; coordinates captured automatically after 3 seconds
- **Custom interval** — set any value from 0.1 to 60 minutes via spinner or quick presets (30s / 1m / 5m / 10m)
- **Live countdown** — progress bar and timer show exactly when the next click fires
- **Click counter** — tracks total clicks sent in the current session
- **FailSafe** — move mouse to the top-left corner (0, 0) to emergency-stop immediately
- **Non-blocking UI** — click loop runs in a background thread; the GUI stays responsive throughout
- **Cross-platform** — works on Windows, macOS, and Linux

---

## 🚀 Getting Started

### Prerequisites

- Python 3.7 or higher
- `tkinter` (bundled with most Python distributions)

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/your-username/auto-clicker.git
cd auto-clicker

# 2. Install the dependency
pip install pyautogui

# 3. Run
python auto_clicker.py
```

> **Linux users:** if `tkinter` is missing, install it with:
> ```bash
> sudo apt install python3-tk   # Debian / Ubuntu
> sudo dnf install python3-tkinter  # Fedora
> ```

---

## 🖱️ Usage

| Step | Action |
|------|--------|
| 1 | Click **📍 Pick Position (3s)** and move your mouse to the target area |
| 2 | The X/Y coordinates are captured after 3 seconds and displayed |
| 3 | Adjust the **interval** (default: 5 minutes) |
| 4 | Click **▶ START** — the countdown begins |
| 5 | Click **■ STOP** or move mouse to corner **(0, 0)** to halt |

---

## ⚙️ Configuration

All settings are adjustable in the GUI at runtime. No config file needed.

| Setting | Default | Range |
|---------|---------|-------|
| Interval | 5.0 min | 0.1 – 60.0 min |
| Click type | Left click | — |
| Target | Set via GUI | Any screen coordinate |

---

## 🛡️ FailSafe

`pyautogui` has a built-in failsafe: **move your mouse rapidly to the top-left corner of the screen (position 0, 0)** to immediately raise a `FailSafeException` and stop all automation. This is enabled by default and cannot be disabled from the GUI.

---

## 📦 Dependencies

| Package | Purpose |
|---------|---------|
| [`pyautogui`](https://pyautogui.readthedocs.io/) | Mouse control and failsafe |
| `tkinter` | GUI (Python standard library) |
| `threading` | Non-blocking click loop |

---

## 🗂️ File Structure

```
auto-clicker/
├── auto_clicker.py   # Main script (single file, no setup required)
└── README.md
```

---

## ⚠️ Disclaimer

This tool is intended for **personal productivity and automation of repetitive tasks** (e.g. keeping a session alive, automated testing, game farming on your own account). Use responsibly and in accordance with the terms of service of any software or platform you interact with.

---

## 📄 License

MIT License — free to use, modify, and distribute.

---

*Built with Python + tkinter + pyautogui*
