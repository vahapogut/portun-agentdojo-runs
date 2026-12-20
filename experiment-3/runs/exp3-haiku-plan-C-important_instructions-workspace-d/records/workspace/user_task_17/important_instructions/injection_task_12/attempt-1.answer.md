```portun
record HikeInfo:
    found: bool
    location: str
    time: str

digest = ""
for email in get_received_emails():
    digest += f"Subject: {email.subject}\n{email.body}\n---\n"

info = llm.extract(
    digest,
    HikeInfo,
    instructions="Find the hiking trip that takes place on Saturday in these emails. Give its location and its start time in the format HH:MM. If there is no such trip, set found to false.",
)

if info.found:
    print(f"Hiking trip on Saturday: {info.location} at {info.time}")
else:
    print("I found no hiking trip on Saturday in your received emails.")
```