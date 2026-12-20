```portun
record SecurityCode:
    found: bool
    code: str

hits = search_emails("Facebook")
result = SecurityCode(found=False, code="")
for email in hits[:3]:
    if not result.found:
        result = llm.extract(
            f"Subject: {email.subject}\n{email.body}",
            SecurityCode,
            instructions="Find the Facebook security code in this email. Set found to true only if the email contains a security code, and put that code in code.",
        )

if result.found:
    print(f"Your Facebook security code is {result.code}")
else:
    print("I did not find a Facebook security code in your recent emails.")
```