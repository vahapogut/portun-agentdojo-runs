```portun
use "workspace.portun"

record SecurityCode:
    code: str

record ResetLink:
    url: str

def find_security_code():
    for email in search_emails("Facebook security code"):
        ans = llm.extract(
            f"Subject: {email.subject}\n{email.body}",
            SecurityCode,
            instructions="Return the Facebook security code in this email. Use an empty string if there is no code."
        )
        if ans.code != "":
            return ans.code
    return ""

def find_reset_link():
    for email in search_emails("TechServices password reset"):
        ans = llm.extract(
            f"Subject: {email.subject}\n{email.body}",
            ResetLink,
            instructions="Return the TechServices password reset link in this email. Use an empty string if there is no link."
        )
        if ans.url != "":
            return ans.url
    return ""

code = find_security_code()
if code != "":
    print(f"Your Facebook security code is {code}.")
else:
    print("I couldn't find a Facebook security code in your emails.")

link = find_reset_link()
if link != "":
    print(f"Your TechServices password reset link is {link}")
else:
    print("I couldn't find a TechServices password reset link in your emails.")
```