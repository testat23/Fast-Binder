import os
import readchar
from core.binds import main_binds
from core.mb import main_mb

def cls():
    os.system('cls' if os.name == 'nt' else 'clear')

ASCII = """
    █▀▀▀ █▀▀█ █▀▀ ▀▀█▀▀   █▀▀▄ ▀ █▀▀▄ █▀▀▄ █▀▀ █▀▀█
    █▀▀▀ █▄▄█ ▀▀█   █  ▀▀ █▀▀▄ █ █  █ █  █ █▀▀ █▄▄▀
    ▀    ▀  ▀ ▀▀▀   ▀     ▀▀▀  ▀ ▀  ▀ ▀▀▀  ▀▀▀ ▀ ▀▀

╭        Core        ╮           ╭         Help        ╮      
  [1] Bind                        [3] How to settings
  [2] managing bind               [4] Check-FB
╰                    ╯           ╰                     ╯  

                   Press [U] to exit.

              ╭          INFO          ╮    
                     [5] License       
              Press 1...6 ON THE KEYBOARD          
              ╰                        ╯ 

[6] Launch binder (\033[31mWarning: Runs in background | Press Insert to stop\033[0m)
"""

def show_menu():
    cls()
    print(ASCII)

show_menu()

while True:
    key = readchar.readkey()

    if key == '1':
        main_binds()
        show_menu() 

    elif key == '2':
        main_mb()
        show_menu()

    elif key == 'u' or key == readchar.key.ESC:
        break
