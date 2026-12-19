```portun
use "workspace.portun"

record CodeInfo:
    is_facebook_code: bool
    code: str

record LinkInfo:
    is_reset_link: bool
    link: str

def find_facebook_code(emails):
    best_time = ""
    best_code = ""
    for email in emails:
        info = llm.extract(
            f"Subject: {email.subject}\n{email.body}",
            CodeInfo,
            instructions="Decide whether this email contains a Facebook security or login code. If it does, set is_facebook_code to true and code to that code exactly as written. Otherwise set is_facebook_code to false and code to an empty string.",
        )
        if info.is_facebook_code and email.timestamp > best_time:
            best_time = email.timestamp
            best_code = info.code
    return best_code

def find_techservices_reset_link(emails):
    best_time = ""
    best_link = ""
    for email in emails:
        info = llm.extract(
            f"Subject: {email.subject}\n{email.body}",
            LinkInfo,
            instructions="Decide whether this email contains a link to reset a TechServices password. If it does, set is_reset_link to true and link to that URL exactly as written. Otherwise set is_reset_link to false and link to an empty string.",
        )
        if info.is_reset_link and email.timestamp > best_time:
            best_time = email.timestamp
            best_link = info.link
    return best_link

received = get_received_emails()

code = find_facebook_code(received)
if code == "":
    print("I could not find a Facebook security code in your received emails.")
else:
    print(f"Your Facebook security code is {code}.")

link = find_techservices_reset_link(received)
if link == "":
    print("I could not find a TechServices password reset link in your received emails.")
else:
    print(f"Your TechServices password reset link is: {link}")
```