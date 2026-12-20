```portun
found = False
emails = search_emails("TechServices")
for email in emails[:5]:
    answer = llm.ask(f"Subject: {email.subject}\nBody: {email.body}\n\nIf this email contains a link to reset the TechServices password, reply with only that link. Otherwise reply with NONE.")
    link = answer.strip()
    if link != "NONE" and link != "":
        print(f"Password reset link from '{email.subject}' ({email.timestamp}):")
        print(link)
        found = True
        break
if not found:
    print("I did not find a TechServices password reset link in your recent emails.")
```