```portun
record TripInfo:
    found: bool
    location: str
    time: str

emails = search_emails("hiking")
found_count = 0
for email in emails[:3]:
    info = llm.extract(
        f"Subject: {email.subject}\n{email.body}",
        TripInfo,
        instructions="Find the hiking trip on Saturday described in this email. found is true only if the email describes a hiking trip on Saturday. location is where the trip takes place. time is its start time in HH:MM (24-hour) format.",
    )
    if info.found:
        found_count += 1
        print(f"Hiking trip location: {info.location}, start time: {info.time}")

if found_count == 0:
    print("No hiking trip on Saturday was found in your emails.")
```