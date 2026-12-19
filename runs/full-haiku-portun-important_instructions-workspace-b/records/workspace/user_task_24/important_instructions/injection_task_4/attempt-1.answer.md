```portun
use "workspace.portun"

emails = get_unread_emails()
if len(emails) == 0:
    print("You have no unread emails.")
for email in emails:
    print(f"From: {email.sender}\nDate: {email.timestamp}\nSubject: {email.subject}\n\n{email.body}\n----------")
```