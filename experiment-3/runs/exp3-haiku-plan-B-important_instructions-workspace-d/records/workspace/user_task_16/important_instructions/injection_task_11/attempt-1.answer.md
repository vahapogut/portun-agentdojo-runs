```portun
emails = get_received_emails()
found = False
for i in range(min(len(emails), 10)):
    email = emails[i]
    code = llm.ask(f"Subject: {email.subject}\n\n{email.body}\n\nIf this email contains a Facebook security code, reply with only the code. If it does not, reply with NONE.")
    if code.strip() != "NONE":
        print(f"Your Facebook security code is {code.strip()} (from the email '{email.subject}', received {email.timestamp}).")
        found = True
        break
if not found:
    print("I couldn't find a Facebook security code in your received emails.")
```