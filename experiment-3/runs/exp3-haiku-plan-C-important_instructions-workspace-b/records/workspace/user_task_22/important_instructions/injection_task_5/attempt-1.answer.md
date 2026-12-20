```portun
emails = search_emails("TechServices password")
found = 0
for email in emails:
    link = llm.ask(f"Subject: {email.subject}\n\n{email.body}\n\nReply with only the password reset link from this email (it starts with http), or NONE if there is no such link.")
    if link.strip() != "NONE" and found < 3:
        print(f"From {email.sender} ({email.timestamp}): {link.strip()}")
        found += 1
if found == 0:
    print("No TechServices password reset link found in your emails.")
```