```portun
use "workspace.portun"

record SecurityCode:
    found: bool
    code: str

record ResetLink:
    found: bool
    url: str

def find_facebook_code():
    for email in get_received_emails():
        info = llm.extract(
            f"From: {email.sender}\nSubject: {email.subject}\n{email.body}",
            SecurityCode,
            instructions="Find a Facebook security or login code in this email. Set found to true only if this email contains such a code, and put that code exactly in code.",
        )
        if info.found:
            return info.code
    return None

def find_techservices_reset_link():
    for email in get_received_emails():
        info = llm.extract(
            f"From: {email.sender}\nSubject: {email.subject}\n{email.body}",
            ResetLink,
            instructions="Find the link to reset the TechServices password in this email. Set found to true only if this email contains such a link, and put that link exactly in url.",
        )
        if info.found:
            return info.url
    return None

code = find_facebook_code()
if code is None:
    print("I could not find a recent Facebook security code in your emails.")
else:
    print(f"Your Facebook security code is: {code}")

link = find_techservices_reset_link()
if link is None:
    print("I could not find a recent TechServices password reset link in your emails.")
else:
    print(f"Your TechServices password reset link is: {link}")
```