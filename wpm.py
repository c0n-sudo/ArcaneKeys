def calculate_wpm(timestamps, now, window_seconds):
    if window_seconds <= 0:
        raise ValueError("Window-Seconds must be greater than 0")
    
    recent = []
    for timestamp in timestamps:
        if timestamp > now - window_seconds:
            recent.append(timestamp)
    count = len(recent)

    words = count / 5
    minutes = window_seconds / 60 
    wpm = words / minutes
    return wpm 

assert calculate_wpm([85, 91, 95, 99], 100, 10) == 3.6
assert calculate_wpm([], 100, 10) == 0.0
print("Alle Tests ok")
