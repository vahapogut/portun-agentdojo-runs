```portun
record SecurityCode:
    found: bool
    code: str

found_any = False
for email in search_emails("Facebook"):
    result = llm.extract(
        f"Subject: {email.subject}\n{email.body}",
        SecurityCode,
        instructions="Find a Facebook security or login code in this email. Set found to true only if the email gives one, and put that code in code. Otherwise set found to false and code to an empty string.",
    )
    if result.found:
        found_any = True
        print(f"Your Facebook security code is {result.code}.")

if not found_any:
    print("I did not find a Facebook security code in your emails.")
```