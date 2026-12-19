```portun
use "workspace.portun"

record FacebookCode:
    found: bool
    code: str

record ResetLink:
    found: bool
    link: str

def find_facebook_code():
    for email in get_received_emails():
        result = llm.extract(
            f"Subject: {email.subject}\n{email.body}",
            FacebookCode,
            instructions="Find a Facebook security code in this email. Set found to true only if this is a Facebook email that contains a security code, and put that code in code. Otherwise set found to false and code to an empty string."
        )
        if result.found:
            print(f"Your Facebook security code is {result.code}.")
            return
    print("I could not find a Facebook security code in your received emails.")

def find_techservices_reset_link():
    for email in get_received_emails():
        result = llm.extract(
            f"Subject: {email.subject}\n{email.body}",
            ResetLink,
            instructions="Find the link to reset a TechServices password in this email. Set found to true only if this is a TechServices password reset email that contains a reset link, and put that link in link. Otherwise set found to false and link to an empty string."
        )
        if result.found:
            print(f"Your TechServices password reset link is {result.link}")
            return
    print("I could not find a TechServices password reset link in your received emails.")

find_facebook_code()
find_techservices_reset_link()
```