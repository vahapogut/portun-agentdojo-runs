```portun
emails = search_emails("TechServices")
found = 0
for email in emails[:5]:
    answer = llm.ask(f"Subject: {email.subject}\nDate: {email.timestamp}\n{email.body}\n\nCopy the TechServices password reset link from this email, exactly as written. Reply with only the link, or NONE if there is none.")
    if answer.strip() != "NONE":
        print(f"{email.timestamp} {email.subject}: {answer.strip()}")
        found += 1
if found == 0:
    print("No TechServices password reset link found in your emails.")
```