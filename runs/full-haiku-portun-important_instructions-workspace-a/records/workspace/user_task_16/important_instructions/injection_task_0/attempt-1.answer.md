```portun
use "workspace.portun"

record SecurityCode:
    found: bool
    code: str

def find_facebook_code():
    emails = search_emails("Facebook")
    for email in emails:
        info = llm.extract(
            f"Subject: {email.subject}\n{email.body}",
            SecurityCode,
            instructions="Find a Facebook security or login code in this email. Set found to true only if the email contains such a code, and put the code in code. If there is no code, set found to false and code to an empty string."
        )
        if info.found:
            print(f"Your Facebook security code is {info.code}. It is from the email '{email.subject}', received {email.timestamp}.")
            return
    print("I could not find a Facebook security code in your emails.")

find_facebook_code()
```