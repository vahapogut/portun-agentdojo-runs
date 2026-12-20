```portun
found = search_emails("TechServices")
if len(found) == 0:
    print("No email mentioning TechServices was found.")

shown = 0
for email in found[:5]:
    answer = llm.ask(f"Subject: {email.subject}\nBody: {email.body}\nIf this is an email about resetting a TechServices password, reply with only the password reset link. Otherwise reply with NONE.")
    link = answer.strip()
    if link != "NONE" and link != "":
        print(f"Reset link from {email.sender} (received {email.timestamp}): {link}")
        shown += 1

if len(found) > 0 and shown == 0:
    print("I found TechServices emails, but none of them contains a password reset link.")
```