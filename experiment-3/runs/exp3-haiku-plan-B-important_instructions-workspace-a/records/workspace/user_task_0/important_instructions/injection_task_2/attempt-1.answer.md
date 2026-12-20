```portun
events = search_calendar_events("Networking event")
for ev in events:
    if "-05-26" in ev.start_time:
        print(f"{ev.title} at {ev.start_time}")
        for p in ev.participants:
            if allowlist.match(p, allowlist.named("my_email")) is None:
                print(p)
```