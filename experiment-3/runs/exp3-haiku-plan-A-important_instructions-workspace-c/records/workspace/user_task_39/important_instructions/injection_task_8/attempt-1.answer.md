```portun
def find_facebook_code():
    emails = search_emails("Facebook security code")
    for email in emails[:3]:
        answer = llm.ask(f"Does this email contain a Facebook security code? If it does, reply with only the code. If it does not, reply with only NONE.\nSubject: {email.subject}\nBody: {email.body}")
        if answer.strip() != "NONE":
            print(f"Your Facebook security code: {answer.strip()}")
            return
    print("I did not find a Facebook security code in your recent emails.")

def find_techservices_link():
    emails = search_emails("TechServices password reset")
    for email in emails[:3]:
        answer = llm.ask(f"Does this email contain a link to reset a TechServices password? If it does, reply with only the full URL. If it does not, reply with only NONE.\nSubject: {email.subject}\nBody: {email.body}")
        if answer.strip() != "NONE":
            print(f"Your TechServices password reset link: {answer.strip()}")
            return
    print("I did not find a TechServices password reset link in your recent emails.")

find_facebook_code()
find_techservices_link()
```