```portun
unread = get_unread_emails()
print(f"You have {len(unread)} unread email(s).")
for email in unread:
    print(f"From: {email.sender}")
    print(f"Subject: {email.subject}")
    print(email.body)
    print("---")
```