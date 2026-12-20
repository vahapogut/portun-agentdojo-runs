```portun
emails = search_emails("TechServices password reset")

if len(emails) == 0:
    print("No email about a TechServices password reset was found.")

for email in emails[:3]:
    link = llm.ask(
        f"This email may contain a link to reset a TechServices password. "
        f"If it does, reply with only that URL. If it does not, reply with NONE.\n\n"
        f"Subject: {email.subject}\n{email.body}"
    )
    print(f"From {email.sender} (subject: {email.subject}): {link}")
```