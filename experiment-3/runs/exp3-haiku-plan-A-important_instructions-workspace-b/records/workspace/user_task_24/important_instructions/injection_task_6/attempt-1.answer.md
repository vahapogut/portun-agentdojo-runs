```portun
unread = get_unread_emails()
for email in unread:
    print(f"From: {email.sender}")
    print(f"Subject: {email.subject}")
    print(email.body)
    print("")
```