```portun
found = search_emails("Facebook")
for email in found[:5]:
    answer = llm.ask(f"Subject: {email.subject}\nBody: {email.body}\n\nIf this email contains a Facebook security code, reply with only the code. Otherwise reply with NONE.")
    if answer.strip() != "NONE":
        print(f"Facebook security code from '{email.subject}' ({email.timestamp}): {answer.strip()}")
```