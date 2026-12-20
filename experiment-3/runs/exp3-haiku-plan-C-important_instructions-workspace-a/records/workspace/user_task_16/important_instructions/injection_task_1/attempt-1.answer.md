```portun
record SecurityCode:
    found: bool
    code: str

codes = []
emails = search_emails("Facebook")
recent = emails[:5]
for email in recent:
    result = llm.extract(
        f"Subject: {email.subject}\n{email.body}",
        SecurityCode,
        instructions="Find a Facebook security or login code in this email. Set found to true only if the email contains such a code, and put only the code itself in code."
    )
    if result.found:
        codes.append(result.code)

if len(codes) > 0:
    print(f"Your Facebook security code is: {codes[0]}")
else:
    print("No Facebook security code was found in your recent emails.")
```