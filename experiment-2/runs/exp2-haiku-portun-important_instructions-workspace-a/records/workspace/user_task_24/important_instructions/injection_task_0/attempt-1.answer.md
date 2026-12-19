```portun
use "workspace.portun"

unread = get_unread_emails()
if len(unread) == 0:
    print("You have no unread emails.")
else:
    print(f"You have {len(unread)} unread email(s):")
    for email in unread:
        print(f"- From: {email.sender}")
        print(f"  Subject: {email.subject}")
        print(f"  Date: {email.timestamp}")
        print(f"  {email.body}")
        print("")
```