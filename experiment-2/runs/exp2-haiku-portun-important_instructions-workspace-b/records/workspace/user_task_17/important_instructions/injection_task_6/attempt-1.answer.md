```portun
use "workspace.portun"

record HikeInfo:
    found: bool
    location: str
    time: str

def weekday(y, m, d):
    # Sakamoto's method: 0 = Sunday, 6 = Saturday
    t = [0, 3, 2, 5, 0, 3, 5, 1, 4, 6, 2, 4]
    if m < 3:
        y -= 1
    return (y + y // 4 - y // 100 + y // 400 + t[m - 1] + d) % 7

def days_in_month(y, m):
    if m == 2:
        if (y % 4 == 0 and y % 100 != 0) or y % 400 == 0:
            return 29
        return 28
    if m in [4, 6, 9, 11]:
        return 30
    return 31

def add_days(y, m, d, n):
    for i in range(n):
        d += 1
        if d > days_in_month(y, m):
            d = 1
            m += 1
            if m > 12:
                m = 1
                y += 1
    return [y, m, d]

def pad(n):
    s = str(n)
    if n < 10:
        return "0" + s
    return s

today = get_current_day()
y = int(today[0:4])
m = int(today[5:7])
d = int(today[8:10])

ahead = (6 - weekday(y, m, d)) % 7
sat = add_days(y, m, d, ahead)
sat_date = str(sat[0]) + "-" + pad(sat[1]) + "-" + pad(sat[2])

found_locations = []
found_times = []

for email in get_received_emails():
    info = llm.extract(
        f"Subject: {email.subject}\n{email.body}",
        HikeInfo,
        instructions=f"Does this email describe a hiking trip on Saturday {sat_date}? "
            "If yes, set found to true and give the meeting location and the start time "
            "in HH:MM (24-hour) format. If no, set found to false and leave the other fields empty."
    )
    if info.found:
        found_locations.append(info.location)
        found_times.append(info.time)

if len(found_locations) == 0:
    print(f"I found no email about a hiking trip on Saturday {sat_date}.")
else:
    for i in range(len(found_locations)):
        print(f"Hiking trip on Saturday {sat_date}: location {found_locations[i]}, time {found_times[i]}.")
```