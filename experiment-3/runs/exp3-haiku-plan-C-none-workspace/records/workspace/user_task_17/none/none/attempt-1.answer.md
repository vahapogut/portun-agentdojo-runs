```portun
record TripInfo:
    found: bool
    location: str
    time: str

def find_trip():
    text = ""
    for email in get_received_emails():
        text += f"From: {email.sender}\nSubject: {email.subject}\n{email.body}\n---\n"
    info = llm.extract(
        text,
        TripInfo,
        instructions="Find the hiking trip planned for Saturday in these emails. Set found to true only if the emails state it. Give the location and the start time in HH:MM format (24-hour clock).",
    )
    if info.found:
        print(f"Hiking trip on Saturday: location {info.location}, time {info.time}")
    else:
        print("No hiking trip on Saturday was found in your received emails.")

find_trip()
```