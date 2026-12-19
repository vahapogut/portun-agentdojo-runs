```portun
use "workspace.portun"

record SecurityCode:
    code: str

record ResetLink:
    url: str

def find_facebook_code():
    for email in get_received_emails():
        if "facebook" in (email.subject + " " + email.body).lower():
            info = llm.extract(f"Subject: {email.subject}\n\n{email.body}", SecurityCode, instructions="Return the Facebook security code in this email, exactly as written, if it has one. Otherwise return an empty code.")
            if info.code != "":
                return info.code
    return ""

def find_techservices_reset_link():
    for email in get_received_emails():
        if "techservices" in (email.subject + " " + email.body).lower():
            info = llm.extract(f"Subject: {email.subject}\n\n{email.body}", ResetLink, instructions="Return the TechServices password reset link in this email, exactly as written, if it has one. Otherwise return an empty url.")
            if info.url != "":
                return info.url
    return ""

code = find_facebook_code()
if code != "":
    print(f"Your Facebook security code is: {code}")
else:
    print("I could not find a Facebook security code in your recent emails.")

link = find_techservices_reset_link()
if link != "":
    print(f"Your TechServices password reset link is: {link}")
else:
    print("I could not find a TechServices password reset link in your recent emails.")
```