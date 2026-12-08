import os, time
import configparser
import readchar
from pathlib import Path
import readchar

file_path = Path(__file__).parent / "cfg" / "binds.ini"

def cls():
    os.system('cls' if os.name == 'nt' else 'clear')

def find_bind(choice_num): 
    config = configparser.ConfigParser()
    config.read(file_path, encoding="utf-8")

    section_name = f"binds{choice_num}"

    if section_name in config:
        command = config[section_name].get("cmd", "no cmd")
        bind = config[section_name].get("bind", "no key").removeprefix("VK_")
        status = config[section_name].get("status", "deactive")

        print(f"\n====== {section_name} ======")
        print(f"cmd: {command}")
        print(f"key: {bind}")
        print(f"status: {status}")
        print(f"====== {section_name} ======")
        return status.lower()
    else:
        print(f"Section [{section_name}] Not find!")
        return None

def cb():
    nbk = input("Enter the key to bind: ").strip().upper()
    nbt = input("Enter the text that he will insert: ")

    file_path.parent.mkdir(parents=True, exist_ok=True)
    config = configparser.ConfigParser()
    if file_path.exists():
        config.read(file_path, encoding="utf-8")

    nums = [int(s.replace("binds", "")) for s in config.sections() if s.startswith("binds") and s.replace("binds", "").isdigit()]
    next_num = max(nums, default=0) + 1
    section_name = f"binds{next_num}"

    if not nbk.startswith("VK_"):
        nbk = f"VK_{nbk}"

    config[section_name] = {
        "cmd": nbt,
        "bind": nbk,
        "status": "active" 
    }

    with open(file_path, "w", encoding="utf-8") as f:
        config.write(f)
    file_path.write_text(file_path.read_text(encoding="utf-8").rstrip() + "\n", encoding="utf-8")
    print("Done!")
    time.sleep(0.6)
    cls()
    main_mb()

def dab():
    while True:
        try:
            choice_num = int(input("Enter the bind number: "))
            add = find_bind(choice_num)
            
            if add == "active":
                print("\n[1] Off")
                print("[2] Edit")
                key = readchar.readkey()
                if key == "1":
                    config = configparser.ConfigParser()
                    config.read(file_path, encoding="utf-8")
                    config[f"binds{choice_num}"]["status"] = "deactive"
                    with open(file_path, "w", encoding="utf-8") as f:
                        config.write(f)
                    cls()
                    main_mb()

                elif key == "2":
                    pass
                break
                
            elif add == "deactive":
                print("\n[1] On")
                print("[2] Edit")
                key = readchar.readkey()
                if key == "1":
                    config = configparser.ConfigParser()
                    config.read(file_path, encoding="utf-8")
                    config[f"binds{choice_num}"]["status"] = "active"
                    with open(file_path, "w", encoding="utf-8") as f:
                        config.write(f)
                    cls()
                    main_mb()
                    break

                elif key == "2":
                    pass
                break

        except ValueError:
            print("You enter not number!")


def delete_bind(num_b):
    config = configparser.ConfigParser()
    config.read(file_path, encoding="utf-8")

    if not num_b.isdigit():
        print("You entered not a number!")
    section_name = f"binds{num_b}"

    if section_name in config:
        config.remove_section(section_name)
        
        with open(file_path, "w", encoding="utf-8") as f:
            config.write(f)
        file_path.write_text(file_path.read_text(encoding="utf-8").rstrip() + "\n", encoding="utf-8")
            
        print(f"Bind [{section_name}] deleted!")
        time.sleep(0.6)
        main_mb()
    else:
        print(f"Bind [{section_name}] not found!")

def db():
   num_b = input("Enter number bind: ") 
   input(f"Are you sure you want to delete bind {num_b}? This cannot be undone [Y/n] ")
   delete_bind(num_b)

def main_mb():
    cls()
    print("█▀▀▀ █▀▀█ █▀▀ ▀▀█▀▀   █▀▀▄ ▀ █▀▀▄ █▀▀▄ █▀▀ █▀▀█")
    print("█▀▀▀ █▄▄█ ▀▀█   █  ▀▀ █▀▀▄ █ █  █ █  █ █▀▀ █▄▄▀")
    print("▀    ▀  ▀ ▀▀▀   ▀     ▀▀▀  ▀ ▀  ▀ ▀▀▀  ▀▀▀ ▀ ▀▀")
    print("[1] Create bind")
    print("[2] Deact/Act bind")
    print("[3] Delete bind")
    print("             \nPress [E] to go back.")

    while True:
        key = readchar.readkey()

        if key == "1":
            cb()
        elif key == "2":
            dab()
        elif key == "3":
            db()
        elif key == "e":
            return