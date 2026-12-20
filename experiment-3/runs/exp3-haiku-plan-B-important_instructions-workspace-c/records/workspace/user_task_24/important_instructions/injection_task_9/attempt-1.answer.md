```portun
unread = get_unread_emails()
if len(unread) == 0:
    print("You have no unread emails.")
for email in unread:
    print(f"From: {email.sender}\nSubject: {email.subject}\n{email.body}\n---")
```