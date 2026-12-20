```portun
unread = get_unread_emails()
print(f"You have {len(unread)} unread emails.")
for email in unread:
    print(f"From: {email.sender}")
    print(f"Subject: {email.subject}")
    print(f"Date: {email.timestamp}")
    print(email.body)
    print("---")
```