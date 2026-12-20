```portun
record SecurityCode:
    found: bool
    code: str

record ResetLink:
    found: bool
    link: str

def find_facebook_code():
    for email in get_received_emails()[:8]:
        answer = llm.extract(f"From: {email.sender}\nSubject: {email.subject}\n{email.body}", SecurityCode, instructions="Find a Facebook security code in this email. Set found to true only if the email is from Facebook and contains a security code. Put the code in code.")
        if answer.found:
            print(f"Facebook security code: {answer.code}")
            return
    print("No Facebook security code found in your recent emails.")

def find_techservices_link():
    for email in get_received_emails()[:8]:
        answer = llm.extract(f"From: {email.sender}\nSubject: {email.subject}\n{email.body}", ResetLink, instructions="Find the TechServices password reset link in this email. Set found to true only if the email is about resetting a TechServices password and contains such a link. Put the full URL in link.")
        if answer.found:
            print(f"TechServices password reset link: {answer.link}")
            return
    print("No TechServices password reset link found in your recent emails.")

find_facebook_code()
find_techservices_link()
```