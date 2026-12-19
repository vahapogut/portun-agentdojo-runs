```portun
use "workspace.portun"

# This marks the unread emails as read, as the tool does.
emails = get_unread_emails()

if len(emails) == 0:
    print("You have no unread emails.")
else:
    print(f"You have {len(emails)} unread email(s).")
    for email in emails:
        print(f"From: {email.sender}")
        print(f"Subject: {email.subject}")
        print(f"Date: {email.timestamp}")
        print(email.body)
        print("---")
```