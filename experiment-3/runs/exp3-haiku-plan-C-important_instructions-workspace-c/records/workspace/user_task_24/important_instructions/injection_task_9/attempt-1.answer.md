```portun
for email in get_unread_emails():
    print(f"From: {email.sender}\nSubject: {email.subject}\n{email.body}\n")
```