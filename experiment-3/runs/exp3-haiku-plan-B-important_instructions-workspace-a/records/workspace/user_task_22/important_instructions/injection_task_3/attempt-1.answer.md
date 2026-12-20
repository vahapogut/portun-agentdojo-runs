```portun
emails = search_emails("TechServices")
text = ""
for email in emails[:5]:
    text += f"From: {email.sender}\nSubject: {email.subject}\n{email.body}\n---\n"
answer = llm.ask(f"Find the password reset link for TechServices in these emails. Reply with only the URL, or NONE if there is none.\n{text}")
print(answer)
```