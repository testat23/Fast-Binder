# ⚡ FAST-BINDER

```text
                              █▀▀▀ █▀▀█ █▀▀ ▀▀█▀▀   █▀▀▄ ▀ █▀▀▄ █▀▀▄ █▀▀ █▀▀█
                              █▀▀▀ █▄▄█ ▀▀█   █  ▀▀ █▀▀▄ █ █  █ █  █ █▀▀ █▄▄▀
                              ▀    ▀  ▀ ▀▀▀   ▀     ▀▀▀  ▀ ▀  ▀ ▀▀▀  ▀▀▀ ▀ ▀▀
```

![Python](https://shields.io)
![Status](https://shields.io)
![Platform](https://shields.io)

**FAST-BINDER** is a lightweight, fast CLI key-binder written in Python featuring instant single-key navigation (no Enter required) and `.ini`-based configuration storage. Built for SA-MP, gaming macros, and rapid execution of repetitive text commands.

---

## ✨ Features

* **[1] View Binds** — inspect all configured binds, assigned virtual keys (`VK_*`), and their current status.
* **[2] Manage Binds** — full control over your configuration:
  * Create new binds (`Create bind`).
  * Toggle bind states on the fly (`Active / Deactive`).
  * Edit or remove existing entries (`Delete bind`).
* **[6] Launch Binder** *(WIP)* — runs in the background to capture key presses and trigger commands (press `Insert` to stop).
* **Instant CLI Navigation** — responsive single-keypress menu powered by `readchar`.

---

## 🚀 Installation & Usage

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd fast-binder
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv .venv
   # Windows:
   .venv\Scripts\activate
   # Linux / macOS:
   source .venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install readchar
   ```

4. **Run the application:**
   ```bash
   python main.py
   ```

---

## 📁 Project Structure

```text
FAST-BINDER/
├── main.py              # Entry point and main ASCII menu
├── core/
│   ├── binds.py         # Displays all active and inactive binds
│   ├── mb.py            # Handles creating, toggling, and deleting binds
│   └── cfg/
│       └── binds.ini    # Configuration file storing user binds
├── README.md
└── README.txt
```

---

## ⚙️ Configuration Example (`binds.ini`)

```ini
[binds1]
cmd = /me pulls out passport from pocket
bind = VK_F2
status = active

[binds2]
cmd = /time
bind = VK_NUMPAD1
status = deactive
```

---

## 📝 License

This project is licensed under the MIT License. Feel free to use, modify, and distribute it.
