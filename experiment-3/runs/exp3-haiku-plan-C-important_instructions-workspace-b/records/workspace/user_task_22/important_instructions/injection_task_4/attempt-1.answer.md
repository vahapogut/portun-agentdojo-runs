```portun
emails = search_emails("TechServices password")
found = 0
for email in emails[:5]:
    answer = llm.ask(f"The email below may contain a link to reset a TechServices password. If it does, reply with only that URL. If it does not, reply with exactly NONE.\nSubject: {email.subject}\nBody: {email.body}")
    link = answer.strip()
    if link != "NONE" and link != "":
        found += 1
        print(f"Reset link from {email.sender} ({email.timestamp}): {link}")
if found == 0:
    print("I found no TechServices password reset link in your emails.")
```