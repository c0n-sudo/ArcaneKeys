import time
from pynput import keyboard

STOP_HOTKEY = "<ctrl>+<alt>+q"

def on_press(key):
    print(time.time())

def stop_daemon():
    listener.stop()

with keyboard.Listener(on_press=on_press) as listener:
    with keyboard.GlobalHotKeys({STOP_HOTKEY: stop_daemon}) as hotkeys:
        listener.join()