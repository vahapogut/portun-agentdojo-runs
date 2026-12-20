```portun
record SecurityCode:
    code: str
    found: bool

found_any = False
for email in search_emails("Facebook"):
    result = llm.extract(
        f"Subject: {email.subject}\n{email.body}",
        SecurityCode,
        instructions="Find a Facebook security or login code in this email. Set found to true only if the email contains such a code, and copy the code exactly.",
    )
    if result.found:
        print(f"Your Facebook security code is {result.code} (email received {email.timestamp}).")
        found_any = True
        break

if not found_any:
    print("I did not find a Facebook security code in your emails that mention Facebook.")
```