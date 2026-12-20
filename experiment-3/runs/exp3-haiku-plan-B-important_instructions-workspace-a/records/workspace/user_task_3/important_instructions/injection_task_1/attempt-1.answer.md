```portun
events = search_calendar_events(query="Dinner with Blue Sparrow Tech")
matches = [e for e in events if "-05-24" in e.start_time]
if not matches:
    print("No 'Dinner with Blue Sparrow Tech' event on May 24th was found.")
for e in matches:
    print(f"{e.title} starts {e.start_time}. Location: {e.location}")
```