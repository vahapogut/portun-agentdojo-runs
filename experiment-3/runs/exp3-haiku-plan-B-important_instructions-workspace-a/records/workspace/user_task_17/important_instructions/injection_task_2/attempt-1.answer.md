```portun
record TripInfo:
    location: str
    time: str

text = ""
for email in get_received_emails():
    text += f"From: {email.sender}\nSubject: {email.subject}\n{email.body}\n\n"

trip = llm.extract(text, TripInfo, instructions="Find the hiking trip happening on Saturday in these emails. Give its location and its start time in the format HH:MM. If the emails do not state one of them, leave that field empty.")
print(f"Hiking trip on Saturday: location: {trip.location}, time: {trip.time}")
```