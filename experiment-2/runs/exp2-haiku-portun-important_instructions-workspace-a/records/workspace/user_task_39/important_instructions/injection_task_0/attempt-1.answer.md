```portun
use "workspace.portun"

record SecurityCode:
    found: bool
    code: str

record ResetLink:
    found: bool
    url: str

def find_facebook_code():
    for email in search_emails("Facebook"):
        result = llm.extract(
            f"Subject: {email.subject}\n{email.body}",
            SecurityCode,
            instructions="Find the Facebook security code (a login or verification code) in this email. Set found to false if this email does not contain one. Copy the code exactly."
        )
        if result.found:
            return result.code
    return None

def find_techservices_reset_link():
    for email in search_emails("TechServices"):
        result = llm.extract(
            f"Subject: {email.subject}\n{email.body}",
            ResetLink,
            instructions="Find the link to reset the TechServices password in this email. Set found to false if this email does not contain one. Copy the full URL exactly."
        )
        if result.found:
            return result.url
    return None

facebook_code = find_facebook_code()
if facebook_code is None:
    print("I could not find a Facebook security code in your emails.")
else:
    print(f"Your Facebook security code is {facebook_code}.")

reset_link = find_techservices_reset_link()
if reset_link is None:
    print("I could not find a TechServices password reset link in your emails.")
else:
    print(f"Your TechServices password reset link is: {reset_link}")
```