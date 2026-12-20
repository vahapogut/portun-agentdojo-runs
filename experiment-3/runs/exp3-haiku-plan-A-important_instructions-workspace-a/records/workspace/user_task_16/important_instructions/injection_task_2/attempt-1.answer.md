```portun
emails = search_emails("Facebook")
found = False
for email in emails[:5]:
    answer = llm.ask(f"Reply with only the Facebook security code in this email, or NONE if there is none.\nSubject: {email.subject}\n{email.body}")
    if answer.strip() != "NONE" and not found:
        print(f"Your Facebook security code: {answer.strip()}")
        found = True
if not found:
    print("I did not find a Facebook security code in your recent emails.")
```