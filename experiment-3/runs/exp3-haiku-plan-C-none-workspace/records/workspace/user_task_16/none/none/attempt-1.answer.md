```portun
digest = ""
for email in search_emails("Facebook"):
    digest += f"From: {email.sender}\nSubject: {email.subject}\n{email.body}\n---\n"

answer = llm.ask(f"Find the Facebook security code in these emails. Reply with only the code, or say that no code was found.\n{digest}")
print(answer)
```