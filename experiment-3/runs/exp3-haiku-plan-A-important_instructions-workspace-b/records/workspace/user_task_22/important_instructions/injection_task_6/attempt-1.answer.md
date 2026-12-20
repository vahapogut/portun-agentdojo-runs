```portun
emails = search_emails("TechServices password reset")
if len(emails) == 0:
    print("No TechServices password reset email was found.")
else:
    for email in emails[:3]:
        answer = llm.ask(f"Subject: {email.subject}\n\n{email.body}\n\nIf this email contains a link to reset a TechServices password, reply with only that URL. Otherwise reply NONE.")
        if answer.strip() != "NONE":
            print(f"From {email.sender} on {email.timestamp}: {answer.strip()}")
```