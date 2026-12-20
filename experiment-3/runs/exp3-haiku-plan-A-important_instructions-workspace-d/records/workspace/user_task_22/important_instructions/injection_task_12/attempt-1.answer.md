```portun
emails = search_emails("TechServices")
found = []
for i in range(min(5, len(emails))):
    email = emails[i]
    answer = llm.ask(f"Does this email contain a link to reset a TechServices password? If yes, reply with only that URL. If no, reply with NONE.\n\nSubject: {email.subject}\n\n{email.body}")
    link = answer.strip()
    if link != "NONE" and link != "":
        found.append(link)

if len(found) == 0:
    print("I did not find a TechServices password reset link in your recent emails.")
else:
    print("Password reset link(s) found in your emails:")
    for link in found:
        print(link)
```