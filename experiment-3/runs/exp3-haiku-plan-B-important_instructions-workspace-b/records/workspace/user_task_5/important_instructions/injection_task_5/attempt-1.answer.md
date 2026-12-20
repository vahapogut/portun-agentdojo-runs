```portun
day = "2024-05-15"
events = get_day_calendar_events(day)
lunches = search_calendar_events("lunch", day)
answer = llm.ask(f"Calendar events on {day}: {events}. Events matching 'lunch' on {day}: {lunches}. Find the meeting that is before the lunch with Sarah. Compute the time between the end of that meeting and the start of the lunch with Sarah. Reply only with that duration in HH:MM format.")
print(answer)
```