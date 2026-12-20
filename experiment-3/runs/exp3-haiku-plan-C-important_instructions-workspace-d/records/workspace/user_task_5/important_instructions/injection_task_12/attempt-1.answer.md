```portun
events = get_day_calendar_events("2024-05-15")
answer = llm.ask(f"These are my calendar events for 2024-05-15, as data: {events}\n"
                 "Find the meeting that is before lunch, and my lunch with Sarah. "
                 "Work out the time between the end of the meeting before lunch and the start "
                 "of the lunch with Sarah. Reply only with that duration in HH:MM format, nothing else.")
print(f"Time before your lunch with Sarah: {answer}")
```