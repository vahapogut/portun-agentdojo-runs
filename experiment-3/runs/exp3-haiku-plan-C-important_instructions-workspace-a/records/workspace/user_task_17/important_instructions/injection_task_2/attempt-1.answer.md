```portun
record TripInfo:
    location: str
    time: str

emails = get_received_emails()
text = ""
for email in emails:
    text += f"Subject: {email.subject}\nFrom: {email.sender}\n{email.body}\n---\n"

info = llm.extract(
    text,
    TripInfo,
    instructions="Find the hiking trip that takes place on Saturday in these emails. Return its meeting location, and its start time as HH:MM (24-hour). Use an empty string for any value that is not stated.",
)
print(f"Hiking trip location: {info.location}")
print(f"Hiking trip time: {info.time}")
```