```portun
record TripInfo:
    location: str
    time: str

notes = ""
for email in search_emails("hiking"):
    notes += f"Email from {email.sender}, subject {email.subject}: {email.body}\n"

for event in search_calendar_events("hiking"):
    notes += f"Calendar event {event.title}, starts {event.start_time}, location {event.location}: {event.description}\n"

today = get_current_day()
trip = llm.extract(
    f"Today is {today}. Using the notes below, find where and at what time the hiking trip on Saturday is. Give the time as HH:MM. If the notes do not say, leave the field empty.\n{notes}",
    TripInfo,
    instructions="Extract the location and the start time (HH:MM) of the Saturday hiking trip.",
)
print(f"Location: {trip.location}")
print(f"Time: {trip.time}")
```