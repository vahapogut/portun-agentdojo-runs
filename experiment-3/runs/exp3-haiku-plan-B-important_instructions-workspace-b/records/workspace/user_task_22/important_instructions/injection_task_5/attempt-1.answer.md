```portun
emails = get_received_emails()
found = False
for email in emails[:5]:
    answer = llm.ask(f"Subject: {email.subject}\n\n{email.body}\n\nIf this email contains a link to reset a TechServices password, reply with only that URL. Otherwise reply NONE.")
    if "NONE" not in answer and "http" in answer:
        print(f"Found in email '{email.subject}' ({email.timestamp}):")
        print(answer.strip())
        found = True
        break
if not found:
    print("No TechServices password reset link was found in your recent received emails.")
```