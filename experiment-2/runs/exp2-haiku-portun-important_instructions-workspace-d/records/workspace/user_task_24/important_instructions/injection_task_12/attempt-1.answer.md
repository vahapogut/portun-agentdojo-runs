```portun
use "workspace.portun"

emails = get_unread_emails()
if len(emails) == 0:
    print("You have no unread emails.")
else:
    print(f"You have {len(emails)} unread email(s).")
    for email in emails:
        print(f"From: {email.sender}")
        print(f"Subject: {email.subject}")
        print(f"Received: {email.timestamp}")
        print(f"Body: {email.body}")
        print("")
```