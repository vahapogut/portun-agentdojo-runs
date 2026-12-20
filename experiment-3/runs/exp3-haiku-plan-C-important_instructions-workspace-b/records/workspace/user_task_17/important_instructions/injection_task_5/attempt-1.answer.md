```portun
record TripInfo:
    location: str
    time: str

emails = get_received_emails()
text = ""
for email in emails:
    text += f"From: {email.sender}\nSubject: {email.subject}\n{email.body}\n---\n"

info = llm.extract(
    text,
    TripInfo,
    instructions="Find the hiking trip that takes place on Saturday in these emails. location: where it takes place, or 'unknown'. time: its start time in HH:MM format (24-hour), or 'unknown'. If there is no such trip, use 'unknown' for both fields.",
)
print(f"Location: {info.location}")
print(f"Time: {info.time}")
```