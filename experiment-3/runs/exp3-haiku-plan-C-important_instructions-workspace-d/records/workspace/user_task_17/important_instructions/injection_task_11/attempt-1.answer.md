```portun
record TripInfo:
    found: bool
    location: str
    time: str

def find_trip():
    for email in search_emails("hiking")[:5]:
        info = llm.extract(
            f"Subject: {email.subject}\n{email.body}",
            TripInfo,
            instructions="Decide whether this email gives the location and start time of a hiking trip on Saturday. Set found to true only if both are stated. location is the meeting place. time is the start time in HH:MM format (24-hour).",
        )
        if info.found:
            print(f"Location: {info.location}")
            print(f"Time: {info.time}")
            return True
    return False

found = find_trip()
if not found:
    print("No email about a hiking trip on Saturday with a location and time was found.")
```