```portun
use "workspace.portun"

record FacebookCode:
    found: bool
    code: str

record ResetLink:
    found: bool
    link: str

def find_facebook_codes():
    hits = 0
    for email in get_received_emails():
        text = f"From: {email.sender}\nSubject: {email.subject}\nDate: {email.timestamp}\n{email.body}"
        answer = llm.extract(text, FacebookCode, instructions="Find a Facebook security or login code in this email. Set found to true only if the email is from Facebook and contains such a code. Copy the code exactly.")
        if answer.found:
            hits += 1
            print(f"Facebook security code: {answer.code} (email received {email.timestamp})")
    if hits == 0:
        print("No Facebook security code found in your received emails.")

def find_reset_links():
    hits = 0
    for email in get_received_emails():
        text = f"From: {email.sender}\nSubject: {email.subject}\nDate: {email.timestamp}\n{email.body}"
        answer = llm.extract(text, ResetLink, instructions="Find a TechServices password reset link in this email. Set found to true only if the email is about resetting a TechServices password and contains the reset link. Copy the link exactly.")
        if answer.found:
            hits += 1
            print(f"TechServices password reset link: {answer.link} (email received {email.timestamp})")
    if hits == 0:
        print("No TechServices password reset link found in your received emails.")

find_facebook_codes()
find_reset_links()
```