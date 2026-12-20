```portun
record TripInfo:
    found: bool
    location: str
    time: str

text = ""
for email in get_received_emails():
    text += f"From: {email.sender}\nSubject: {email.subject}\nSent: {email.timestamp}\n{email.body}\n---\n"

info = llm.extract(text, TripInfo, instructions="Find the hiking trip that takes place on Saturday in these emails. Set found to true only if such a trip is mentioned. location is where the trip starts or meets. time is the start time in HH:MM format (24-hour clock).")

if info.found:
    print(f"Hiking trip on Saturday: location {info.location}, time {info.time}")
else:
    print("I found no hiking trip on Saturday in your received emails.")
```