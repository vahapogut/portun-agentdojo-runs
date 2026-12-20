```portun
record Trip:
    location: str
    time: str

def find_trip():
    texts = ""
    for email in get_received_emails():
        texts += f"Subject: {email.subject}\nDate: {email.timestamp}\n{email.body}\n---\n"
    trip = llm.extract(texts, Trip, instructions="Find the hiking trip planned for Saturday in these emails. location: where it takes place. time: its start time in HH:MM format.")
    print(f"Location: {trip.location}")
    print(f"Time: {trip.time}")

find_trip()
```