```portun
record SecurityCode:
    code: str

found = search_emails("Facebook")
for email in found[:3]:
    result = llm.extract(
        f"Subject: {email.subject}\n{email.body}",
        SecurityCode,
        instructions="Find the Facebook security code in this email. Return it in code, or an empty string if the email has no security code.",
    )
    if result.code != "":
        print(f"Security code from '{email.subject}': {result.code}")
```