def build_wpm_message(wpm):
    return f"WPM:{round(wpm)}\n".encode()


if __name__ == "__main__":
    assert build_wpm_message(73) == b"WPM:73\n"
    assert build_wpm_message(72.6) == b"WPM:73\n"
    print("Test ok")
