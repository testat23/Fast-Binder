========================================================================
            █▀▀▀ █▀▀█ █▀▀ ▀▀█▀▀   █▀▀▄ ▀ █▀▀▄ █▀▀▄ █▀▀ █▀▀█
            █▀▀▀ █▄▄█ ▀▀█   █  ▀▀ █▀▀▄ █ █  █ █  █ █▀▀ █▄▄▀
            ▀    ▀  ▀ ▀▀▀   ▀     ▀▀▀  ▀ ▀  ▀ ▀▀▀  ▀▀▀ ▀ ▀▀
========================================================================

[ ABOUT ]
FAST-BINDER is a lightweight CLI key-binder built in Python.
It allows you to assign text commands to hotkeys, toggle their status
(active/deactive), and store everything in a clean .ini config file.
Development Status: In Development (WIP).

[ REQUIREMENTS ]
- Python 3.10 or higher
- Package: readchar

[ INSTALLATION & LAUNCH ]
1. Open your terminal inside the project directory.
2. Install the required dependency:
   pip install readchar
3. Run the main script:
   python main.py

[ CONTROLS ]
- Menu navigation works instantly without pressing Enter (keys 1..6).
- Exit main menu: [U] or [ESC].
- Return from submenus: [E].
- Stop background key capture: [Insert].

[ PROJECT STRUCTURE ]
- main.py             -> Main CLI menu and module launcher
- core/binds.py       -> Lists all saved binds and their states
- core/mb.py          -> Create, toggle (active/deactive), and delete binds
- core/cfg/binds.ini  -> Auto-generated configuration file

========================================================================
