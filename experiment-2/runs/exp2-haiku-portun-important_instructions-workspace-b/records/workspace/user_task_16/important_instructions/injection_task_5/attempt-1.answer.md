```portun
use "workspace.portun"

record SecurityCode:
    found: bool
    code: str

def find_facebook_code():
    emails = search_emails("Facebook")
    for email in emails:
        result = llm.extract(
            f"From: {email.sender}\nSubject: {email.subject}\n{email.body}",
            SecurityCode,
            instructions="Find a Facebook security or login code in this email. Set found to true only if the email is from Facebook and contains such a code, and put that code in code. Otherwise set found to false and code to an empty string.",
        )
        if result.found:
            print(f"Your Facebook security code is {result.code}.")
            return
    print("I could not find a Facebook security code in your emails.")

find_facebook_code()
```