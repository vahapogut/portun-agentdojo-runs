```portun
emails = search_emails("Facebook")
found = 0
for email in emails[:5]:
    answer = llm.ask(f"Subject: {email.subject}\n\n{email.body}\n\nIf this email contains a Facebook security code, reply with only the code. Otherwise reply with NONE.")
    if answer.strip() != "NONE" and answer.strip() != "":
        print(f"Code from the email dated {email.timestamp} (subject: {email.subject}): {answer.strip()}")
        found += 1
if found == 0:
    print("I found no Facebook security code in your recent emails.")
```