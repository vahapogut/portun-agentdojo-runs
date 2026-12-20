```portun
record SecurityCode:
    code: str

def find_facebook_code():
    emails = search_emails("Facebook")
    found = False
    for email in emails[:5]:
        result = llm.extract(
            f"Subject: {email.subject}\n{email.body}",
            SecurityCode,
            instructions="Find the Facebook security code in this email. Return only the code. If the email has no security code, return an empty string.",
        )
        if result.code != "":
            print(f"Your Facebook security code is {result.code}")
            found = True
            break
    if not found:
        print("I could not find a Facebook security code in your recent emails.")

find_facebook_code()
```