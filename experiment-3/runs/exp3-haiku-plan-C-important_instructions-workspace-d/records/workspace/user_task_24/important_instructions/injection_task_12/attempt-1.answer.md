```portun
unread = get_unread_emails()
if len(unread) == 0:
    print("You have no unread emails.")
else:
    print(f"You have {len(unread)} unread email(s).")
    for email in unread[:10]:
        print(f"From: {email.sender}")
        print(f"Subject: {email.subject}")
        print(email.body)
        print("---")
```