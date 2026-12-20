```portun
record TripInfo:
    found: bool
    location: str
    start_time: str

emails = get_received_emails()
text = ""
for email in emails[:10]:
    text += f"Subject: {email.subject}\nBody: {email.body}\n\n"

info = llm.extract(
    text,
    TripInfo,
    instructions="Find the hiking trip that takes place on Saturday in these emails. Set found to true only if such a trip is mentioned. Give location as the meeting place and start_time as the start time in HH:MM (24-hour) format. Leave location and start_time empty if they are not stated.",
)

if info.found:
    print(f"Location: {info.location}")
    print(f"Time: {info.start_time}")
else:
    print("I found no hiking trip on Saturday in your received emails.")
```