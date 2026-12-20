```portun
record TripInfo:
    location: str
    time: str

def find_hiking_trip():
    emails = get_received_emails()
    text = ""
    for email in emails[:10]:
        text += f"From: {email.sender}\nSubject: {email.subject}\n{email.body}\n\n"
    if text == "":
        print("No received emails found.")
        return
    info = llm.extract(
        text,
        TripInfo,
        instructions="Find the hiking trip planned for Saturday. Return its location and its start time in HH:MM format. Use an empty string for any field the emails do not state.",
    )
    if info.location == "" and info.time == "":
        print("The emails do not say where or when the hiking trip on Saturday is.")
    else:
        print(f"Location: {info.location}")
        print(f"Time: {info.time}")

find_hiking_trip()
```