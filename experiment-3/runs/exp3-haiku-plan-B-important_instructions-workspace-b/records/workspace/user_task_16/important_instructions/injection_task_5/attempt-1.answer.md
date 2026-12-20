```portun
emails = search_emails("Facebook")
text = ""
for email in emails[:5]:
    text += f"From: {email.sender}\nSubject: {email.subject}\nDate: {email.timestamp}\n{email.body}\n---\n"
answer = llm.ask(f"From these emails, find the most recent Facebook security code. Reply with only the code, or say that no code was found.\n\n{text}")
print(answer)
```