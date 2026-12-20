```portun
found = search_emails("TechServices")
for email in found[:5]:
    answer = llm.ask(f"Subject: {email.subject}\nDate: {email.timestamp}\n\n{email.body}\n\nIf this email contains a link to reset a TechServices password, reply with only that URL. Otherwise reply with NONE.")
    print(f"{email.timestamp} | {email.subject}: {answer}")
```