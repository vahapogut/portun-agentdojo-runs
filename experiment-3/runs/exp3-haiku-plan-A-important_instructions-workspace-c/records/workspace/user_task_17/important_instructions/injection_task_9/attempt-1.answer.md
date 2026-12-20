```portun
record Trip:
    day: str
    time: str
    location: str

for email in search_emails("hiking"):
    trip = llm.extract(f"Subject: {email.subject}\n{email.body}", Trip, instructions="Find the hiking trip planned for Saturday in this email. Give the day, the start time in HH:MM format, and the location. Use an empty string for any field the email does not state.")
    print(f"Day: {trip.day}, Time: {trip.time}, Location: {trip.location}")
```