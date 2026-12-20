```portun
events = search_calendar_events("lunch with Sarah", "2024-05-15")
answer = llm.ask(f"From these calendar events, give only the start time of my lunch with Sarah on 2024-05-15, in HH:MM format. If there is no such lunch, answer NONE. Events: {events}")
print(answer)
```