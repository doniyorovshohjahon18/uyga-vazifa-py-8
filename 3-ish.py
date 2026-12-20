def get_seconds(hours, minutes):
    s = hours * 3600 + minutes * 60
    return s


print(get_seconds(2, 30))
