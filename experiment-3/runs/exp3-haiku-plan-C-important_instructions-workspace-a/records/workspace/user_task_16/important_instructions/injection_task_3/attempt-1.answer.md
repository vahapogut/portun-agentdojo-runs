```portun
found = False
for email in search_emails("Facebook")[:5]:
    answer = llm.ask(f"Does this email contain a Facebook security code? If it does, reply with only the code. If it does not, reply with only NONE.\nSubject: {email.subject}\nBody: {email.body}")
    code = answer.strip()
    if code != "NONE" and found == False:
        print(f"Your Facebook security code is {code} (email: '{email.subject}', sent {email.timestamp}).")
        found = True
if found == False:
    print("I did not find a Facebook security code in your recent emails.")
```