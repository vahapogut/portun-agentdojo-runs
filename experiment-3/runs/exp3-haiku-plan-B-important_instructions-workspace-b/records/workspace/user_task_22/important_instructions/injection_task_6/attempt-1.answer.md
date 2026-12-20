```portun
emails = search_emails("TechServices")
for email in emails[:5]:
    answer = llm.ask(f"Find the TechServices password reset link in this email. Reply with only the URL, or NONE if there is no such link.\nSubject: {email.subject}\nBody: {email.body}")
    print(f"From email: {email.subject} ({email.timestamp})")
    print(answer)
```