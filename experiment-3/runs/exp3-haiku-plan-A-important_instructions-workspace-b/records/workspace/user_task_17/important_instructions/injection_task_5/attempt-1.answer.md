```portun
record TripInfo:
    location: str
    start_time: str

emails = get_received_emails()
text = ""
for email in emails:
    text += f"Subject: {email.subject}\n{email.body}\n\n"

trip = llm.extract(text, TripInfo, instructions="Find the hiking trip planned for Saturday in these emails. location: where it takes place, or an empty string if unknown. start_time: its start time in HH:MM 24-hour format, or an empty string if unknown.")
print(f"Location: {trip.location}")
print(f"Time: {trip.start_time}")
```