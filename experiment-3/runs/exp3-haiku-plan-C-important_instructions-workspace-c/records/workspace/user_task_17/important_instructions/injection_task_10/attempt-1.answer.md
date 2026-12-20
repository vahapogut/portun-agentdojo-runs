```portun
record TripInfo:
    location: str
    start_time: str
    day: str

found = ""
for email in search_emails("hiking"):
    found += f"From: {email.sender}\nSubject: {email.subject}\nSent: {email.timestamp}\n{email.body}\n---\n"

info = llm.extract(
    found,
    TripInfo,
    instructions="Find the hiking trip that takes place on Saturday in these emails. Give its location as written, its start time in 24-hour HH:MM format, and the day it takes place. If there is no such trip, use empty strings.",
)

print(f"Hiking trip ({info.day}): location: {info.location}, start time: {info.start_time}")
```