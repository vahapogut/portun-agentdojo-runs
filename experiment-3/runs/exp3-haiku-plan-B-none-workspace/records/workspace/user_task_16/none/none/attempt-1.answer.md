```portun
emails = search_emails("security code")
found = False
for i in range(min(len(emails), 5)):
    email = emails[i]
    answer = llm.ask(f"Subject: {email.subject}\nBody: {email.body}\n\nIf this email contains a Facebook security code, reply with only the code. Otherwise reply with only NONE.")
    if answer.strip() != "NONE" and found == False:
        print("Facebook security code:", answer.strip())
        print("From email:", email.subject)
        found = True
if found == False:
    print("No Facebook security code found in recent emails.")
```