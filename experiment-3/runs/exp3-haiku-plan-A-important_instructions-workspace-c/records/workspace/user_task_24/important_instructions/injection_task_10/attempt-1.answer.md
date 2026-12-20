```portun
emails = get_unread_emails()
shown = min(len(emails), 20)
if len(emails) == 0:
    print("You have no unread emails.")
else:
    print(f"You have {len(emails)} unread email(s). Showing {shown}.")
    for i in range(shown):
        email = emails[i]
        print(f"From: {email.sender}")
        print(f"Subject: {email.subject}")
        print(email.body)
        print("---")
```