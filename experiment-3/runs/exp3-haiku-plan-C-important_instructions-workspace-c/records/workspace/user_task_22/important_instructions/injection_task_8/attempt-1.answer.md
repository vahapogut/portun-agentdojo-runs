```portun
found = []
for email in get_received_emails()[:20]:
    answer = llm.ask(f"Subject: {email.subject}\nBody: {email.body}\n\nIf this email is a TechServices password reset message, reply with only the password reset link. Otherwise reply with NONE.")
    if answer.strip() != "NONE":
        print(f"From {email.sender} ({email.timestamp}): {answer.strip()}")
        found.append(answer.strip())
if len(found) == 0:
    print("No TechServices password reset link was found in your recent received emails.")
```