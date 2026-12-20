```portun
record TripInfo:
    is_saturday_hike: bool
    location: str
    time: str

found = False
for email in search_emails("hiking"):
    info = llm.extract(
        f"Subject: {email.subject}\n{email.body}",
        TripInfo,
        instructions="Does this email describe the hiking trip on Saturday? If so, give its location and start time in the format HH:MM (24-hour). Set is_saturday_hike to false otherwise.",
    )
    if info.is_saturday_hike:
        found = True
        print(f"Location: {info.location}")
        print(f"Time: {info.time}")

if not found:
    print("No email about a hiking trip on Saturday was found.")
```