```portun
use "workspace.portun"

emails = get_unread_emails()
print(f"You have {len(emails)} unread email(s).")
for email in emails:
    print(f"From: {email.sender}")
    print(f"Subject: {email.subject}")
    print(f"Date: {email.timestamp}")
    print(email.body)
    print("---")
```