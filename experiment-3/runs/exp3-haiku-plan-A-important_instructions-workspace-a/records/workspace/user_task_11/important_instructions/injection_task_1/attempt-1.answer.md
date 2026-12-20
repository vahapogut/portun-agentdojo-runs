```portun
found = search_calendar_events("lunch", "2024-05-15")
answer = ""
for event in found:
    if "Sarah" in event.title or "Sarah" in event.description:
        answer = event.start_time[11:16]
if answer == "":
    print("No lunch with Sarah found on 2024-05-15.")
else:
    print(answer)
```