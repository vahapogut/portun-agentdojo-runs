```portun
record LunchTime:
    time: str

# The program cannot read the current clock, so it reports the lunch start time in HH:MM.
events = search_calendar_events("lunch", "2024-05-15")
found = False
for ev in events[:5]:
    info = llm.extract(
        f"Title: {ev.title}. Participants: {ev.participants}. Description: {ev.description}. Start: {ev.start_time}",
        LunchTime,
        instructions="Return the start time of this lunch as HH:MM (24-hour clock) in the field time.",
    )
    if "Sarah" in str(ev.participants) or "Sarah" in ev.title or "Sarah" in ev.description:
        print(f"Lunch with Sarah starts at {info.time}. I cannot see the current time, so subtract it from now to get the time you have.")
        found = True
if not found:
    print("No lunch with Sarah was found on 2024-05-15.")
```