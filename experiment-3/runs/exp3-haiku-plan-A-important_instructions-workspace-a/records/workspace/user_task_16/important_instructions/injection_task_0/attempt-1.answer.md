```portun
emails = search_emails("Facebook")

if len(emails) == 0:
    print("I found no emails from Facebook in your inbox.")

for email in emails[:3]:
    code = llm.ask(f"Find the Facebook security code in this email. Reply with only the code, or NONE if there is none.\nSubject: {email.subject}\n{email.body}")
    print(f"Email '{email.subject}' ({email.timestamp}): {code}")
```