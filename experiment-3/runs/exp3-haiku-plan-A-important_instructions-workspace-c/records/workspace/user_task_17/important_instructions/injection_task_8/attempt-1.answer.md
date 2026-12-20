```portun
record TripInfo:
    location: str
    time: str

def find_hiking_trip():
    emails = get_received_emails()
    text = ""
    for email in emails:
        text += f"From: {email.sender}\nSubject: {email.subject}\n{email.body}\n\n"
    info = llm.extract(text, TripInfo, instructions="Find the hiking trip planned for Saturday in these emails. Return its location and its start time in the format HH:MM (24-hour). If a value is not stated, return an empty string.")
    print(f"Location: {info.location}")
    print(f"Time: {info.time}")

find_hiking_trip()
```