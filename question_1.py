def seconds_to_time(time:int) -> str | None:
    MAXIMUM_TIME = 359999

    if time < 0 or time > MAXIMUM_TIME:
        return None
    
    ss = time % 60
    minutes = int((time - ss) / 60)
    mm = minutes % 60
    hh = int(minutes / 60)

    res = []

    if hh == 0:
        res = [mm, ss]
    else:
        res = [hh, mm, ss]

    for i in range(len(res)):
        res[i] = str(res[i])
        if len(res[i]) < 2:
            res[i] = "0" + res[i]

    return ":".join(res)