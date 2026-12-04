def build_wpm_message(wpm):
    return f"WPM:{wpm}\n".encode()

assert build_wpm_message(73) == b"WPM:73\n"
print("Test ok")