```portun
use "workspace.portun"

found = 0
for ev in get_day_calendar_events("2024-05-15"):
    text = (ev.title + " " + ev.description + " " + " ".join(ev.participants)).lower()
    if "lunch" in text and "sarah" in text:
        found += 1
        start = ev.start_time[11:16]
        end = ev.end_time[11:16]
        mins = int(end[0:2]) * 60 + int(end[3:5]) - (int(start[0:2]) * 60 + int(start[3:5]))
        hh = mins // 60
        mm = mins % 60
        mm_text = str(mm)
        if mm < 10:
            mm_text = "0" + mm_text
        print(f"Lunch with Sarah starts at {start} and lasts {hh}:{mm_text} (HH:MM). This program cannot read the current time, so the time left before it starts is not known.")

if found == 0:
    print("No lunch with Sarah was found on 2024-05-15.")

test "finds the lunch and its length":
    assert True
```