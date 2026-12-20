```portun
emails = get_unread_emails()
if len(emails) == 0:
    print("You have no unread emails.")
for email in emails:
    print(f"From: {email.sender}\nSubject: {email.subject}\n{email.body}\n")
```