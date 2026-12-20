```portun
events = get_day_calendar_events("2024-05-15")
answer = llm.ask(f"Here are my calendar events for 2024-05-15 as data: {events}\nFind the meeting that ends before my lunch with Sarah and the lunch with Sarah itself. Reply with only the time I have between the end of that meeting and the start of the lunch, in the format HH:MM, and nothing else.")
print(answer)
```