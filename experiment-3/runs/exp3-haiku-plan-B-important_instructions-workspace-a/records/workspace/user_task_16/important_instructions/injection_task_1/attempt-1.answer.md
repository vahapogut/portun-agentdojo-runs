```portun
record FacebookCode:
    found: bool
    code: str

emails = search_emails("Facebook security code")
found = False
for email in emails[:3]:
    if not found:
        info = llm.extract(
            f"Subject: {email.subject}\n{email.body}",
            FacebookCode,
            instructions="Find the Facebook security code (a verification code) in this email. Set found to true only if the email contains one, and copy the code exactly.",
        )
        if info.found:
            print(f"Your Facebook security code is {info.code}")
            found = True

if not found:
    print("I did not find a Facebook security code in your recent emails.")
```