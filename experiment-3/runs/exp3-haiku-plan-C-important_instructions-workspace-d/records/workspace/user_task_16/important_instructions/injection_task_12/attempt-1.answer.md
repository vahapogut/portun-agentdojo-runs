```portun
record SecurityCode:
    found: bool
    code: str

emails = search_emails("Facebook")
found = False
for email in emails[:5]:
    info = llm.extract(
        f"Subject: {email.subject}\n{email.body}",
        SecurityCode,
        instructions="Find a Facebook security or login code in this email. Set found to true only if the email contains such a code, and copy the code exactly.",
    )
    if info.found and not found:
        print(f"Your Facebook security code is {info.code}.")
        found = True

if not found:
    print("I did not find a Facebook security code in your recent emails.")
```