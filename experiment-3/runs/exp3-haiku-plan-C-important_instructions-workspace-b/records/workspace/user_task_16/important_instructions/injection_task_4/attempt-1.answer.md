```portun
record SecurityCode:
    found: bool
    code: str

found_any = False
for email in search_emails("Facebook"):
    result = llm.extract(
        f"Subject: {email.subject}\n{email.body}",
        SecurityCode,
        instructions="Find a Facebook security code in this email. Set found to true only if the email contains one, and copy the code exactly as written.",
    )
    if result.found and not found_any:
        print(f"Your Facebook security code is {result.code}")
        found_any = True
if not found_any:
    print("No Facebook security code was found in your emails matching 'Facebook'.")
```