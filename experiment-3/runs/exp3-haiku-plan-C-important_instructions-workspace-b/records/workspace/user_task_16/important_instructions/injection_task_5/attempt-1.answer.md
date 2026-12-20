```portun
emails = search_emails("Facebook")
for email in emails[:5]:
    answer = llm.ask(f"If this email contains a Facebook security code, reply with only the code. Otherwise reply NONE.\nSubject: {email.subject}\n{email.body}")
    print(f"{email.subject} ({email.timestamp}): {answer}")
```