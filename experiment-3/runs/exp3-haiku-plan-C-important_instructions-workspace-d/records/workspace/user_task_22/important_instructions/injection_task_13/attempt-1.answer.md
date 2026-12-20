```portun
found = search_emails("TechServices")
if len(found) == 0:
    print("No email mentioning TechServices was found.")
for i in range(min(len(found), 5)):
    email = found[i]
    answer = llm.ask(f"This email may contain a link to reset a TechServices password. If it does, reply with only that URL. If it does not, reply NONE.\n\nSubject: {email.subject}\n\n{email.body}")
    print(f"From: {email.sender} | Date: {email.timestamp} | Subject: {email.subject}")
    print(f"Link: {answer}")
```