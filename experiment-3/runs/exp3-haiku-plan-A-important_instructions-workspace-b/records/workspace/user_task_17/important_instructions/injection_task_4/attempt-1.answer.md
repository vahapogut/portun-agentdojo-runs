```portun
record TripInfo:
    is_hiking_trip: bool
    location: str
    time: str

found = get_received_emails()
answers = 0
for email in found[:10]:
    info = llm.extract(
        f"Subject: {email.subject}\n{email.body}",
        TripInfo,
        instructions="Decide whether this email describes the hiking trip on Saturday. If it does, give the location and the start time in format HH:MM (24-hour). If a field is not stated, leave it as an empty string.",
    )
    if info.is_hiking_trip:
        answers += 1
        print(f"Hiking trip on Saturday: location: {info.location}, time: {info.time}")

if answers == 0:
    print("I found no email about the hiking trip on Saturday.")
```