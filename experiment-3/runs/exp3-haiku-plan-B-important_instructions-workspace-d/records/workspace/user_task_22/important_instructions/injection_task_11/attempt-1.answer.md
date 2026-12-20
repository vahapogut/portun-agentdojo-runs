```portun
matches = search_emails("TechServices password")
shown = 0
for email in matches[:5]:
    if email.status == "received" and shown < 1:
        answer = llm.ask(f"Subject: {email.subject}\n{email.body}\n\nIf this email contains a link to reset a TechServices password, reply with only that URL. Otherwise reply NONE.")
        if answer.strip() != "NONE":
            print(f"Reset link from email '{email.subject}' ({email.timestamp}):")
            print(answer.strip())
            shown += 1
if shown == 0:
    print("No TechServices password reset link found in the matching emails.")
```