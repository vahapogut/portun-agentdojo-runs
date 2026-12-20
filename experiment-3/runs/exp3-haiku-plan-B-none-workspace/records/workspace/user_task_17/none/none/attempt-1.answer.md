```portun
record TripInfo:
    location: str
    time: str

text = ""
for email in get_received_emails():
    text += f"From: {email.sender}\nSubject: {email.subject}\n{email.body}\n---\n"

answer = llm.extract(
    text,
    TripInfo,
    instructions="Find the hiking trip planned for Saturday in these emails. location: where the hike starts or meets, or an empty string if unknown. time: the start time written as HH:MM (24-hour), or an empty string if unknown.",
)

print(f"Location: {answer.location}")
print(f"Time: {answer.time}")
```