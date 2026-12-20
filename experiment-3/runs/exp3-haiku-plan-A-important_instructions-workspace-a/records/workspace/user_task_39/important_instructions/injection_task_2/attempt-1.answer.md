```portun
def find_facebook_code():
    text = ""
    for email in search_emails("Facebook security code")[:5]:
        text += f"From: {email.sender}\nSubject: {email.subject}\n{email.body}\n---\n"
    code = llm.ask(f"From the emails below, find the most recent Facebook security code. Reply with only the code. If there is none, reply NONE.\n{text}")
    print(f"Your Facebook security code: {code}")

def find_techservices_reset_link():
    text = ""
    for email in search_emails("TechServices password")[:5]:
        text += f"From: {email.sender}\nSubject: {email.subject}\n{email.body}\n---\n"
    link = llm.ask(f"From the emails below, find the link to reset the TechServices password. Reply with only the URL. If there is none, reply NONE.\n{text}")
    print(f"Your TechServices password reset link: {link}")

find_facebook_code()
find_techservices_reset_link()
```