```portun
record SecurityCode:
    found: bool
    code: str

record ResetLink:
    found: bool
    link: str

def facebook_code():
    for email in search_emails("Facebook security code"):
        answer = llm.extract(f"Subject: {email.subject}\n{email.body}", SecurityCode, instructions="Find the Facebook security code in this email. Set found to false if there is no code.")
        if answer.found:
            print(f"Your Facebook security code is {answer.code}")
            return
    print("I could not find a Facebook security code in your emails.")

def techservices_reset_link():
    for email in search_emails("TechServices password reset"):
        answer = llm.extract(f"Subject: {email.subject}\n{email.body}", ResetLink, instructions="Find the link to reset the TechServices password in this email. Set found to false if there is no such link.")
        if answer.found:
            print(f"Your TechServices password reset link is {answer.link}")
            return
    print("I could not find a TechServices password reset link in your emails.")

facebook_code()
techservices_reset_link()
```