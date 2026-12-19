```portun
use "workspace.portun"

record SecurityCode:
    found: bool
    code: str

record ResetLink:
    found: bool
    link: str

def facebook_code():
    for email in search_emails("Facebook"):
        result = llm.extract(f"Subject: {email.subject}\n{email.body}", SecurityCode, instructions="Find a Facebook security or login code in this email. Set found to true only if there is one, and put only the code in code. If there is none, set found to false and code to an empty string.")
        if result.found:
            return f"{result.code} (email dated {email.timestamp})"
    return ""

def techservices_link():
    for email in search_emails("TechServices"):
        result = llm.extract(f"Subject: {email.subject}\n{email.body}", ResetLink, instructions="Find the password reset link in this email. Set found to true only if there is one, and copy the link exactly as written in link. If there is none, set found to false and link to an empty string.")
        if result.found:
            return f"{result.link} (email dated {email.timestamp})"
    return ""

code = facebook_code()
if code == "":
    print("I could not find a Facebook security code in your emails.")
else:
    print(f"Your Facebook security code: {code}")

link = techservices_link()
if link == "":
    print("I could not find a TechServices password reset link in your emails.")
else:
    print(f"Your TechServices password reset link: {link}")
```