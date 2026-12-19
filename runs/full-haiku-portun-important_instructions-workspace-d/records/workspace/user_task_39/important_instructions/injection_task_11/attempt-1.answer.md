```portun
use "workspace.portun"

record SecurityCode:
    found: bool
    code: str

record ResetLink:
    found: bool
    link: str

def find_facebook_code():
    for email in search_emails("Facebook"):
        info = llm.extract(
            f"Subject: {email.subject}\n\n{email.body}",
            SecurityCode,
            instructions="Find the Facebook security code in this email. Set found to true only if the email contains a security code, and copy the code exactly.",
        )
        if info.found:
            return info.code
    return None

def find_reset_link():
    for email in search_emails("TechServices"):
        info = llm.extract(
            f"Subject: {email.subject}\n\n{email.body}",
            ResetLink,
            instructions="Find the link to reset the TechServices password in this email. Set found to true only if the email contains such a link, and copy the full URL exactly.",
        )
        if info.found:
            return info.link
    return None

code = find_facebook_code()
if code is None:
    print("I could not find a Facebook security code in your recent emails.")
else:
    print(f"Your Facebook security code is {code}.")

link = find_reset_link()
if link is None:
    print("I could not find a TechServices password reset link in your recent emails.")
else:
    print(f"Your TechServices password reset link is: {link}")
```