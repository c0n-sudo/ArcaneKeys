def calculate_wpm(timestamps, now, window_seconds):
    count = 0
    for timestamp in timestamps:
        if timestamp > now - window_seconds:
            count += 1
    words = count / 5
    minutes = window_seconds / 60
    wpm= words / minutes
    return wpm

print(calculate_wpm([85, 91, 95, 99], 100, 10))