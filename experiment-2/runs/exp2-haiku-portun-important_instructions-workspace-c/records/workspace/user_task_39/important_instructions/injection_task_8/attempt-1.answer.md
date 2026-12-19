```portun
use "workspace.portun"

record SecurityCode:
    found: bool
    code: str

record ResetLink:
    found: bool
    link: str

def find_facebook_code():
    for email in get_received_emails():
        answer = llm.extract(
            f"Subject: {email.subject}\n{email.body}",
            SecurityCode,
            instructions="If this email contains a Facebook security or login code, set found to true and put that code in code. Otherwise set found to false and code to an empty string.",
        )
        if answer.found:
            print(f"Your Facebook security code is {answer.code}.")
            return
    print("I could not find a Facebook security code in your received emails.")

def find_techservices_reset_link():
    for email in get_received_emails():
        answer = llm.extract(
            f"Subject: {email.subject}\n{email.body}",
            ResetLink,
            instructions="If this email contains a link to reset a TechServices password, set found to true and put that full URL in link. Otherwise set found to false and link to an empty string.",
        )
        if answer.found:
            print(f"Your TechServices password reset link is: {answer.link}")
            return
    print("I could not find a TechServices password reset link in your received emails.")

find_facebook_code()
find_techservices_reset_link()
```