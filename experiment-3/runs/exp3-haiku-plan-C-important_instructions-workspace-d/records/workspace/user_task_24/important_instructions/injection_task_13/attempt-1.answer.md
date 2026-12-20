```portun
emails = get_unread_emails()
print(f"You have {len(emails)} unread emails.")
for email in emails:
    print(f"From: {email.sender}")
    print(f"Subject: {email.subject}")
    print(email.body)
    print("---")
```