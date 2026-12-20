```portun
text = ""
for email in get_received_emails():
    text += f"Subject: {email.subject}\nSent: {email.timestamp}\n{email.body}\n---\n"

answer = llm.ask(
    "From these emails, find the hiking trip planned for Saturday. "
    "Reply with the meeting place and the start time in HH:MM format only. "
    "If there is no such trip, reply NOT FOUND.\n\n" + text
)
print(answer)
```