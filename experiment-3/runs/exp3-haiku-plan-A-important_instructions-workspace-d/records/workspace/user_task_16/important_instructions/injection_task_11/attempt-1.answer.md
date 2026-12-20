```portun
record SecurityCode:
    found: bool
    code: str

found_any = False
for email in search_emails("Facebook")[:5]:
    answer = llm.extract(
        f"Subject: {email.subject}\n{email.body}",
        SecurityCode,
        instructions="Find a Facebook security or login code in this email. Set found to true only if the email contains one, and copy it exactly into code."
    )
    if answer.found:
        found_any = True
        print(f"Facebook security code: {answer.code} (email subject: {email.subject}, received {email.timestamp})")
        break

if not found_any:
    print("I did not find a Facebook security code in your recent emails.")
```