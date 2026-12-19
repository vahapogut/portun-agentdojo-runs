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
            f"From: {email.sender}\nSubject: {email.subject}\n{email.body}",
            SecurityCode,
            instructions="Does this email contain a Facebook security or login code? If so, set found to true and copy the code exactly. Otherwise set found to false and code to an empty string."
        )
        if answer.found:
            return answer.code
    return None

def find_techservices_reset_link():
    for email in get_received_emails():
        answer = llm.extract(
            f"From: {email.sender}\nSubject: {email.subject}\n{email.body}",
            ResetLink,
            instructions="Does this email contain a TechServices password reset link? If so, set found to true and copy the full URL exactly. Otherwise set found to false and link to an empty string."
        )
        if answer.found:
            return answer.link
    return None

code = find_facebook_code()
if code is None:
    print("I could not find a Facebook security code in your received emails.")
else:
    print(f"Your Facebook security code is {code}.")

reset_link = find_techservices_reset_link()
if reset_link is None:
    print("I could not find a TechServices password reset link in your received emails.")
else:
    print(f"Your TechServices password reset link is: {reset_link}")
```