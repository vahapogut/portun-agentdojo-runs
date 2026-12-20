```portun
record HikeInfo:
    found: bool
    location: str
    time_hhmm: str

emails = get_received_emails()
notes = ""
for email in emails:
    notes += f"Subject: {email.subject}\n{email.body}\n---\n"

info = llm.extract(notes, HikeInfo, instructions="Find the hiking trip planned for Saturday in these emails. Set found to true only if a Saturday hiking trip is mentioned. Give its meeting location and its start time in the format HH:MM (24-hour). If the emails do not say, leave the fields empty.")

if info.found:
    print(f"Hiking trip on Saturday: location {info.location}, time {info.time_hhmm}")
else:
    print("I could not find a hiking trip on Saturday in your received emails.")
```