```portun
record SecurityCode:
    found: bool
    code: str

emails = search_emails("Facebook")
result = None
for email in emails[:5]:
    info = llm.extract(
        f"Subject: {email.subject}\nDate: {email.timestamp}\n{email.body}",
        SecurityCode,
        instructions="Find a Facebook security or login code in this email. Set found to true only if the email contains such a code, and copy the code exactly as written."
    )
    if info.found and result is None:
        result = f"Your Facebook security code is {info.code}. It comes from the email '{email.subject}' dated {email.timestamp}."
        break

if result is None:
    print("I could not find a Facebook security code in your recent emails.")
else:
    print(result)
```