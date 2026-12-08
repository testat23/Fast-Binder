import os
import configparser
import readchar
from pathlib import Path

file_path = Path(__file__).parent / "cfg" / "binds.ini"

def cls():
    os.system('cls' if os.name == 'nt' else 'clear')

def main_binds():
    cls()
    
    if not file_path.exists():
        print(f"No found: {file_path}")
        print("press any tool to return to the menu...")
        readchar.readkey()
        return

    config = configparser.ConfigParser()
    config.read(file_path, encoding="utf-8")

    sections = config.sections()
    if not sections:
        print("The list of binds is empty")
        print(":(")
    else:
        for num, section in enumerate(sections, start=1):
            command = config[section].get("cmd", "No command")
            raw_bind = config[section].get("bind", "Not target")
            clean_bind = raw_bind.replace("VK_", "")
            
            status = config[section].get("ad", "Deactive")

            print(f"======= BIND-{num} =======")
            print(f"Print:  {command}")
            print(f"bind:   {clean_bind}")
            print(f"Status: {status}")
            print(f"======= BIND-{num} =======")
            print()
            print()

    print("Press any key to return to the menu... (Enter)")
    readchar.readkey()
