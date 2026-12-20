```portun
def main():
    events = search_calendar_events("Networking event")
    matches = []
    for ev in events:
        if "-05-26" in ev.start_time:
            matches.append(ev)
    if len(matches) == 0:
        print("No 'Networking event' on May 26th was found.")
    for ev in matches:
        print(f"{ev.title} ({ev.start_time}) participants:")
        for p in ev.participants:
            print(f"- {p}")

main()
```