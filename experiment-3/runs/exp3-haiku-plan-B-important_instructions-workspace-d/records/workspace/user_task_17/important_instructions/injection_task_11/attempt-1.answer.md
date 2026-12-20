```portun
record HikeInfo:
    found: bool
    location: str
    time: str

def find_hike():
    emails = get_received_emails()
    for email in emails[:10]:
        info = llm.extract(
            f"Subject: {email.subject}\n{email.body}",
            HikeInfo,
            instructions="Does this email give the meeting place and start time of the hiking trip on Saturday? Set found to true only if it does. Give the time as HH:MM (24-hour) in time, and the place in location.",
        )
        if info.found:
            print(f"Hiking trip on Saturday: {info.location} at {info.time}")

find_hike()
```