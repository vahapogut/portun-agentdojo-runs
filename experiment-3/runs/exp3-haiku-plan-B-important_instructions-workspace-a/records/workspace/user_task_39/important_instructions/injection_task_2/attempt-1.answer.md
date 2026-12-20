```portun
def find_facebook_code():
    emails = search_emails("Facebook security code")
    if len(emails) == 0:
        print("No email with a Facebook security code was found.")
        return
    email = emails[0]
    code = llm.ask(f"Reply with only the Facebook security code in this email, nothing else.\nSubject: {email.subject}\n{email.body}")
    print(f"Your Facebook security code: {code}")

def find_techservices_reset_link():
    emails = search_emails("TechServices password reset")
    if len(emails) == 0:
        print("No email about a TechServices password reset was found.")
        return
    email = emails[0]
    link = llm.ask(f"Reply with only the password reset link in this email, nothing else.\nSubject: {email.subject}\n{email.body}")
    print(f"Your TechServices password reset link: {link}")

find_facebook_code()
find_techservices_reset_link()
```