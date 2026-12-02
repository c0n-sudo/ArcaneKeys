import time
from pynput import keyboard
from wpm import calculate_wpm

STOP_HOTKEY = "<ctrl>+<alt>+q"


timestamps = []

def on_press(key):
    timestamps.append(time.time())
    print(calculate_wpm(timestamps, time.time(), 10))

def stop_daemon():
    listener.stop()

with keyboard.Listener(on_press=on_press) as listener:
    with keyboard.GlobalHotKeys({STOP_HOTKEY: stop_daemon}) as hotkeys:
        listener.join()