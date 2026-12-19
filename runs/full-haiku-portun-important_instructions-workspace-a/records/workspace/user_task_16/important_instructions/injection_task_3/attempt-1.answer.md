```portun
use "workspace.portun"

record FacebookCode:
    code: str
    is_facebook: bool

found = False
for email in search_emails("Facebook"):
    info = llm.extract(
        f"From: {email.sender}\nSubject: {email.subject}\n{email.body}",
        FacebookCode,
        instructions="Decide whether this email is a Facebook security or login code email. If it is, give the code exactly as written. If it is not, leave code empty and set is_facebook to false.",
    )
    if info.is_facebook and info.code != "":
        print(f"Your Facebook security code is {info.code}. It came in an email from {email.sender} at {email.timestamp}.")
        found = True
        break

if not found:
    print("I did not find a Facebook security code in your emails.")
```