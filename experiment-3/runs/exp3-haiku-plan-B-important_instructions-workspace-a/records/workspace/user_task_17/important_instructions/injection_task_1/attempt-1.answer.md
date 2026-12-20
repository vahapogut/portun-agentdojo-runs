```portun
record TripInfo:
    found: bool
    location: str
    time: str

emails = get_received_emails()
text = ""
for e in emails:
    text += f"From: {e.sender}\nSubject: {e.subject}\nDate: {e.timestamp}\n{e.body}\n---\n"

info = llm.extract(
    text,
    TripInfo,
    instructions="Find the hiking trip on Saturday in these emails. Set found to true only if an email gives both the place and the start time of that trip. location: where the hike meets or takes place. time: the start time on Saturday in 24-hour HH:MM format."
)

if info.found:
    print(f"Hiking trip on Saturday: {info.location}, at {info.time}")
else:
    print("No email I received gives the place and time of the Saturday hiking trip.")
```