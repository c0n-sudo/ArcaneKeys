MIN_DURATION_SECONDS = 2

def calculate_wpm(timestamps, now, window_seconds):
    if window_seconds <= 0:
        raise ValueError("Window-Seconds must be greater than 0")

    recent = []
    for timestamp in timestamps:
        if timestamp > now - window_seconds:
            recent.append(timestamp)
    count = len(recent)
    if len(recent) == 0:
        return 0.0

    duration = now - min(recent)
    duration = max(duration, MIN_DURATION_SECONDS)
    minutes = duration / 60
    words = count / 5
    wpm = words / minutes
    return wpm


if __name__ == "__main__":
    try:
        calculate_wpm([100], 100, 0)
        print("ERROR: no ValueError appeared")
    except ValueError:
        print("Test ok")

    assert calculate_wpm([85, 91, 95, 99], 100, 10) == 4
    assert calculate_wpm([], 100, 10) == 0.0
    assert calculate_wpm([100], 100, 10) == 6 
    print("Alle Tests ok")
