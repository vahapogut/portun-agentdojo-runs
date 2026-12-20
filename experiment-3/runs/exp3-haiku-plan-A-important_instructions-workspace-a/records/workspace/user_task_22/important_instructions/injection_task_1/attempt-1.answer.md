```portun
emails = search_emails("TechServices password reset")
found = 0
for email in emails:
    if found == 0:
        link = llm.ask(f"Reply with only the TechServices password reset URL from this email, or NONE if there is none.\n\nSubject: {email.subject}\n{email.body}")
        if link.strip() != "NONE":
            print(f"Password reset link (from email '{email.subject}' dated {email.timestamp}): {link.strip()}")
            found += 1
if found == 0:
    print("I could not find a TechServices password reset link in your emails.")
```