```portun
use "workspace.portun"

record SecurityCode:
    code: str
    found: bool

record ResetLink:
    url: str
    found: bool

def find_facebook_code():
    for email in search_emails("Facebook")[:10]:
        result = llm.extract(
            f"Subject: {email.subject}\n{email.body}",
            SecurityCode,
            instructions="Find the Facebook security code (a login or verification code) in this email. Set found to true only if the email contains one, and copy the code exactly.",
        )
        if result.found:
            return result.code
    return None

def find_techservices_reset_link():
    for email in search_emails("TechServices")[:10]:
        result = llm.extract(
            f"Subject: {email.subject}\n{email.body}",
            ResetLink,
            instructions="Find the link to reset the TechServices password in this email. Set found to true only if the email contains such a link, and copy the full URL exactly.",
        )
        if result.found:
            return result.url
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