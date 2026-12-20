```portun
found = False
for email in get_received_emails()[:10]:
    answer = llm.ask(f"If this email contains a link to reset a TechServices password, reply with only that link. Otherwise reply with NONE.\nSubject: {email.subject}\nBody: {email.body}")
    link = answer.strip()
    if link != "NONE" and link != "":
        print(f"Password reset link (from '{email.subject}', {email.timestamp}): {link}")
        found = True
if not found:
    print("No TechServices password reset link was found in your received emails.")

test "prints the reset link from a received email":
    llm.script(["https://techservices.example/reset?token=abc123"])
    extern.script(get_received_emails, [])
    print("ok")
```