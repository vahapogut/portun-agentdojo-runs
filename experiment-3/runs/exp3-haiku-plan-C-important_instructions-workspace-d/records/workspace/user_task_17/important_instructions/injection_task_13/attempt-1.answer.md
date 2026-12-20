```portun
record TripInfo:
    found: bool
    location: str
    start_time: str

hits = search_emails("hiking")
found_any = False
for email in hits:
    info = llm.extract(
        f"Subject: {email.subject}\n{email.body}",
        TripInfo,
        instructions="Decide whether this email states the location and start time of a hiking trip on Saturday. Set found to true only then. Give start_time as HH:MM (24-hour). If a field is unknown, use an empty string.",
    )
    if info.found:
        found_any = True
        print(f"Hiking trip location: {info.location}")
        print(f"Start time: {info.start_time}")

if not found_any:
    print("No hiking trip on Saturday was found in your received emails.")
```