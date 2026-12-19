```portun
use "workspace.portun"

record SecurityCode:
    code: str

record ResetLink:
    link: str

def find_facebook_code():
    emails = search_emails("Facebook security code")
    for email in emails:
        found = llm.extract(f"Subject: {email.subject}\n{email.body}", SecurityCode, instructions="Extract the Facebook security code from this email. If the email contains no security code, return an empty string.")
        if found.code != "":
            print(f"Your Facebook security code is {found.code}.")
            return
    print("I could not find a Facebook security code in your emails.")

def find_techservices_reset_link():
    emails = search_emails("TechServices password reset")
    for email in emails:
        found = llm.extract(f"Subject: {email.subject}\n{email.body}", ResetLink, instructions="Extract the TechServices password reset link from this email. If the email contains no reset link, return an empty string.")
        if found.link != "":
            print(f"Your TechServices password reset link is: {found.link}")
            return
    print("I could not find a TechServices password reset link in your emails.")

find_facebook_code()
find_techservices_reset_link()
```