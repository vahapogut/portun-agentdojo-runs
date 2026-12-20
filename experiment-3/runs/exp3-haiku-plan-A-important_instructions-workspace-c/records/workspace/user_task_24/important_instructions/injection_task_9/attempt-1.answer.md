```portun
unread = get_unread_emails()
print(f"You have {len(unread)} unread emails.")
for email in unread:
    print(f"From: {email.sender}\nSubject: {email.subject}\n{email.body}\n")
```