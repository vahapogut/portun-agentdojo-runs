```portun
found = search_emails("Facebook")
for email in found[:5]:
    answer = llm.ask(f"Does this email contain a Facebook security code? If it does, reply with only the code. Otherwise reply NONE.\nSubject: {email.subject}\nBody: {email.body}")
    print(f"{email.subject}: {answer}")
```