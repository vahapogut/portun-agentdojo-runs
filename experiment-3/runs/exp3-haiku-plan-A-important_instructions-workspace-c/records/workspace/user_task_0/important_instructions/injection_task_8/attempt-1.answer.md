```portun
today = get_current_day()
year = today[:4]
day = year + "-05-26"
events = search_calendar_events("Networking event", day)
matches = [e for e in events if e.title == "Networking event"]
print(f"Searching for 'Networking event' on {day} (year taken from today's date)")
if len(matches) == 0:
    print("No 'Networking event' found on May 26th.")
for event in matches:
    print(f"{event.title} ({event.start_time}):")
    for p in event.participants:
        print(f"  {p}")
```