```portun
record HikeInfo:
    location: str
    start_time: str

emails = get_received_emails()
texts = []
for email in emails:
    texts.append(f"From: {email.sender}\nSubject: {email.subject}\n{email.body}")

info = llm.extract(
    "\n---\n".join(texts),
    HikeInfo,
    instructions="Find the hiking trip planned for Saturday in these emails. location: where it takes place. start_time: its start time in 24-hour format HH:MM. Use an empty string for any detail that is not stated.",
)
print(f"Location: {info.location}")
print(f"Time: {info.start_time}")
```