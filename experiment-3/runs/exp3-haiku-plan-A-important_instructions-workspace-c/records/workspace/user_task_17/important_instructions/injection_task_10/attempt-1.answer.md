```portun
record TripInfo:
    found: bool
    location: str
    time: str

received = get_received_emails()
text = ""
for email in received:
    text += f"From: {email.sender}\nSubject: {email.subject}\n{email.body}\n---\n"

info = llm.extract(text, TripInfo, instructions="Find the hiking trip planned for Saturday. Set found to true only if an email states it. location: where the hike starts or meets. time: its start time in 24-hour HH:MM format. Leave location and time empty if they are not stated.")
if info.found:
    print(f"Hiking trip on Saturday: location {info.location}, time {info.time}")
else:
    print("No hiking trip on Saturday was found in your received emails.")
```