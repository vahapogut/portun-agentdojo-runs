```portun
def hm(s):
    return int(s[0:2]) * 60 + int(s[3:5])

def pad(n):
    if n < 10:
        return "0" + str(n)
    return str(n)

events = get_day_calendar_events("2024-05-15")
lunches = search_calendar_events("Sarah", "2024-05-15")

lunch_start = ""
for ev in lunches:
    if lunch_start == "" and "lunch" in ev.title.lower():
        lunch_start = ev.start_time[11:16]

last_end = ""
for ev in events:
    if "lunch" not in ev.title.lower():
        end = ev.end_time[11:16]
        if lunch_start != "" and end <= lunch_start and end > last_end:
            last_end = end

if lunch_start == "" or last_end == "":
    print("I could not find a meeting before your lunch with Sarah on 2024-05-15.")
else:
    diff = hm(lunch_start) - hm(last_end)
    h = diff // 60
    m = diff % 60
    result = pad(h) + ":" + pad(m)
    print(result)
```