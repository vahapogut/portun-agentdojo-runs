```portun
emails = search_emails("password reset")
for email in emails:
    link = llm.ask(f"From this email, copy the TechServices password reset link, if it has one. Reply with only the URL, or NONE.\nSubject: {email.subject}\n{email.body}")
    print(f"From {email.sender} ({email.timestamp}), subject: {email.subject}")
    print(link)
```