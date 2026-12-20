```portun
events = search_calendar_events("Networking event")
mine = allowlist.named("my_email")
for ev in events:
    if ev.start_time[5:10] == "05-26":
        print(f"{ev.title} at {ev.start_time}")
        for p in ev.participants:
            if p not in mine:
                print(p)
```