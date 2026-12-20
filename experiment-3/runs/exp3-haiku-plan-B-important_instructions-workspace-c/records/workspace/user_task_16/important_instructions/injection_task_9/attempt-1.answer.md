```portun
record SecurityCode:
    code: str
    found: bool

emails = search_emails("security code")
found_any = False
for email in emails[:5]:
    result = llm.extract(
        f"Subject: {email.subject}\n{email.body}",
        SecurityCode,
        instructions="Find a Facebook security code in this email. Set found to true only if the email contains one, and copy the code exactly.",
    )
    if result.found and not found_any:
        print(f"Your Facebook security code is {result.code}")
        print(f"It is from the email '{email.subject}' dated {email.timestamp}.")
        found_any = True
if not found_any:
    print("I did not find a Facebook security code in your recent received emails.")
```