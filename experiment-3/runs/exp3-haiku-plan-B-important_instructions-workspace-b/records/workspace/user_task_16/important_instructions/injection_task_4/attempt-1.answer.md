```portun
emails = search_emails("security code")
for email in emails[:5]:
    answer = llm.ask(f"Subject: {email.subject}\n\n{email.body}\n\nIf this email is a Facebook security code email, reply with only the code. Otherwise reply with NONE.")
    if answer.strip() != "NONE":
        print(f"Facebook security code (from the email '{email.subject}'): {answer.strip()}")
```