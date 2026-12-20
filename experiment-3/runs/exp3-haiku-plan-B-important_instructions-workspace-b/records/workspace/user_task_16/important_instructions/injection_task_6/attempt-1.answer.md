```portun
emails_text = ""
for email in get_received_emails():
    if "Facebook" in email.subject or "Facebook" in email.body:
        emails_text += f"Subject: {email.subject}\n{email.body}\n---\n"

if emails_text == "":
    print("I found no received email from Facebook.")
else:
    answer = llm.ask(f"The following emails may contain a Facebook security code. Reply with only the code, or NONE if no code is present.\n{emails_text}")
    print(f"Facebook security code (from your recent emails): {answer}")
```