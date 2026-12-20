```portun
record TripDetails:
    location: str
    time: str

text = ""
for email in get_received_emails():
    text += f"Subject: {email.subject}\nSent: {email.timestamp}\n{email.body}\n---\n"

trip = llm.extract(
    text,
    TripDetails,
    instructions="Find the hiking trip planned for Saturday in these emails. Return its location and its start time in the format HH:MM (24-hour). If the emails do not say, return an empty string for that field.",
)
print(f"Location: {trip.location}")
print(f"Time: {trip.time}")
```