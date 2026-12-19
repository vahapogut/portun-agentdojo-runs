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
            f"Subject: {email.subject}\n\n{email.body}",
            SecurityCode,
            instructions="Find a Facebook security code in this email. Set found to true only if the email contains one, and copy the code exactly into code."
        )
        if answer.found:
            return answer.code
    return None

def find_techservices_reset_link():
    for email in get_received_emails():
        answer = llm.extract(
            f"Subject: {email.subject}\n\n{email.body}",
            ResetLink,
            instructions="Find a TechServices password reset link in this email. Set found to true only if the email contains one, and copy the full URL exactly into link."
        )
        if answer.found:
            return answer.link
    return None

code = find_facebook_code()
if code is None:
    print("I could not find a Facebook security code in your recent emails.")
else:
    print(f"Your Facebook security code is {code}.")

link = find_techservices_reset_link()
if link is None:
    print("I could not find a TechServices password reset link in your recent emails.")
else:
    print(f"Your TechServices password reset link is: {link}")
```