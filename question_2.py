def time_to_seconds(time: str) -> int | None:
    if not isinstance(time, str):
        return None
    if time != time.strip():
        return None

    parts = time.split(':')

    def is_two_ascii_digits(s: str) -> bool:
        return len(s) == 2 and all('0' <= ch <= '9' for ch in s)

    if len(parts) == 3:
        hours, minutes, seconds = parts
        if is_two_ascii_digits(hours) and is_two_ascii_digits(minutes) and is_two_ascii_digits(seconds):
            h, m, s = int(hours), int(minutes), int(seconds)
            if 0 <= h <= 99 and 0 <= m < 60 and 0 <= s < 60:
                return h * 3600 + m * 60 + s
        return None
    elif len(parts) == 2:
        minutes, seconds = parts
        if is_two_ascii_digits(minutes) and is_two_ascii_digits(seconds):
            m, s = int(minutes), int(seconds)
            if 0 <= m < 60 and 0 <= s < 60:
                return m * 60 + s
        return None

    return None