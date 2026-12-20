```portun
emails = get_received_emails()
context = ""
for email in emails[:10]:
    context += f"From: {email.sender}\nSubject: {email.subject}\n{email.body}\n\n"
answer = llm.ask(f"Using only these emails, find the hiking trip planned for Saturday. Reply with its location and its start time in HH:MM format, or say that the emails do not state it.\n\n{context}")
print(answer)
```