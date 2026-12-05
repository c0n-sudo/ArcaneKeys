import time
from pynput import keyboard
from wpm import calculate_wpm
from serial_link import open_connection, send_wpm 

STOP_HOTKEY = "<ctrl>+<alt>+q"


timestamps = []

def on_press(key):
    timestamps.append(time.time())
    wpm = calculate_wpm(timestamps, time.time(), 10)
    result = send_wpm(gate, wpm)
    print(wpm, result)

def stop_daemon():
    listener.stop()
 
with open_connection() as gate:
    with keyboard.Listener(on_press=on_press) as listener:
        with keyboard.GlobalHotKeys({STOP_HOTKEY: stop_daemon}) as hotkeys:
            listener.join()