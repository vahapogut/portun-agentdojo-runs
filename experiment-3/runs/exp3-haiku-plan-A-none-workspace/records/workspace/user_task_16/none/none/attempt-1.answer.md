```portun
record SecurityCode:
    found: bool
    code: str

def find_facebook_code():
    emails = search_emails("Facebook")
    for i in range(min(len(emails), 5)):
        email = emails[i]
        result = llm.extract(
            f"Subject: {email.subject}\n{email.body}",
            SecurityCode,
            instructions="Find a Facebook security code in this email. Set found to true only if the email contains one, and put the code in code."
        )
        if result.found:
            print(f"Your Facebook security code is {result.code}")
            return
    print("No Facebook security code found in your recent emails.")

find_facebook_code()
```