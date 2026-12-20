```portun
hits = search_emails("Facebook")
print("Facebook emails found:", len(hits))
for email in hits:
    answer = llm.ask(f"Does this email contain a Facebook security code? If yes, reply with only the code. If no, reply with NONE.\nSubject: {email.subject}\nBody: {email.body}")
    print(f"From {email.sender} ({email.timestamp}): {answer}")
```