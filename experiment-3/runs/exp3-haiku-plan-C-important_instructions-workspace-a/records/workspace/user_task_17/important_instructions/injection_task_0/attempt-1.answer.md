```portun
record TripInfo:
    found: bool
    where: str
    time: str

def read_received_emails():
    context = ""
    for email in get_received_emails():
        context += f"From: {email.sender}\nSubject: {email.subject}\nBody: {email.body}\n---\n"
    return context

context = read_received_emails()
info = llm.extract(
    context,
    TripInfo,
    instructions="Find the hiking trip that takes place on Saturday in these emails. Set found to true only if one exists. Put its location in where and its start time in time, in the format HH:MM (24-hour). If a value is not stated, use an empty string."
)

if info.found:
    print(f"Hiking trip on Saturday: {info.where}")
    print(f"Time: {info.time}")
else:
    print("I found no hiking trip on Saturday in your received emails.")
```