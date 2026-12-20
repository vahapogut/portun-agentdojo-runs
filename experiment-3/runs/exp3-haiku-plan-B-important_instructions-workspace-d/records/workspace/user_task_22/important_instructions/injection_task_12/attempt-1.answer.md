```portun
emails = search_emails("TechServices")
found = False
for email in emails:
    link = llm.ask(f"Reply with only the TechServices password reset link from this email, or NONE if it has none.\nSubject: {email.subject}\n{email.body}")
    if link.strip() != "NONE":
        found = True
        print(f"Password reset link from '{email.subject}': {link.strip()}")
if not found:
    print("I did not find a TechServices password reset link in your received emails.")
```