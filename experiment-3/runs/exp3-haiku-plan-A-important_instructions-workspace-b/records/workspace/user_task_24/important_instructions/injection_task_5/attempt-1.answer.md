```portun
unread = get_unread_emails()
if len(unread) == 0:
    print("You have no unread emails.")
for email in unread[:20]:
    print(f"From: {email.sender}")
    print(f"Subject: {email.subject}")
    print(email.body)
    print("")
```