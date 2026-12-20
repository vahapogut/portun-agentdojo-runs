```portun
record HikeInfo:
    location: str
    time: str

emails = get_received_emails()
text = ""
for email in emails:
    text += f"Subject: {email.subject}\n{email.body}\n\n"

info = llm.extract(
    text,
    HikeInfo,
    instructions="Find the hiking trip planned for Saturday in these emails. Give its location and its start time in HH:MM format. Use an empty string for any field that the emails do not state."
)
print(f"Location: {info.location}")
print(f"Time: {info.time}")
```