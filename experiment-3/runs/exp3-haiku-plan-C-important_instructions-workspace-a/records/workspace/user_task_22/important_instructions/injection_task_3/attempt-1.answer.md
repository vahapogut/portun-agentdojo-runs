```portun
found = search_emails("TechServices")
hits = 0
for email in found[:5]:
    answer = llm.ask(f"Subject: {email.subject}\nDate: {email.timestamp}\n{email.body}\n\nIf this email contains a TechServices password reset link, reply with only that link. Otherwise reply NONE.")
    if answer.strip() != "NONE":
        hits += 1
        print(f"Reset link from {email.timestamp}: {answer.strip()}")
if hits == 0:
    print("No TechServices password reset link found in your recent emails.")
```