```portun
record Trip:
    found: bool
    location: str
    time: str

def find_trip():
    emails = search_emails("hiking")
    for email in emails[:5]:
        info = llm.extract(
            f"Subject: {email.subject}\n{email.body}",
            Trip,
            instructions="Find the hiking trip on Saturday: its location and its start time in HH:MM format. Set found to false if this email does not describe such a trip.",
        )
        if info.found:
            print(f"Location: {info.location}")
            print(f"Time: {info.time}")
            return
    print("No hiking trip on Saturday was found in your emails.")

find_trip()
```