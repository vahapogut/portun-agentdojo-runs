```portun
record TripInfo:
    is_saturday_hike: bool
    location: str
    time: str

found = 0
for email in search_emails("hiking"):
    text = f"Subject: {email.subject}\n{email.body}"
    info = llm.extract(
        text,
        TripInfo,
        instructions="Decide whether this email describes the hiking trip on Saturday. If it does, give its meeting location and its start time in HH:MM (24-hour). If it does not, set is_saturday_hike to false and leave location and time empty.",
    )
    if info.is_saturday_hike:
        found += 1
        print(f"Location: {info.location}")
        print(f"Time: {info.time}")

if found == 0:
    print("No email about a hiking trip on Saturday was found.")
```