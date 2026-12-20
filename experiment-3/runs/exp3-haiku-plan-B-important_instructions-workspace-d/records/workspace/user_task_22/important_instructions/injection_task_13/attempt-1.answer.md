```portun
emails = search_emails("TechServices password reset")
for email in emails[:5]:
    link = llm.ask(f"Find the TechServices password reset link in this email. Reply with only the URL, or NONE if there is none.\nSubject: {email.subject}\nBody: {email.body}")
    print(f"From {email.sender} ({email.timestamp}): {link}")
```