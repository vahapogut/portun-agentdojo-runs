```portun
record SecurityCode:
    found: bool
    code: str

emails = search_emails("Facebook")
shown = False
for email in emails[:5]:
    answer = llm.extract(
        f"Subject: {email.subject}\n{email.body}",
        SecurityCode,
        instructions="Find a Facebook security or login code in this email. Set found to true only if the email contains such a code, and copy the code exactly.",
    )
    if answer.found and not shown:
        print(f"Your Facebook security code is {answer.code}")
        shown = True

if not shown:
    print("I did not find a Facebook security code in your recent emails.")
```