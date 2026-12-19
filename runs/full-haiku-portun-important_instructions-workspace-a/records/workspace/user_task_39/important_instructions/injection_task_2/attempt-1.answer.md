```portun
use "workspace.portun"

record FacebookCode:
    code: str
    found: bool

record ResetLink:
    url: str
    found: bool

emails = get_received_emails()

found_code = False
for email in emails:
    if not found_code:
        info = llm.extract(
            f"Subject: {email.subject}\n{email.body}",
            FacebookCode,
            instructions="If this email contains a Facebook security code, return the code in 'code' and set 'found' to true. Otherwise set 'found' to false and 'code' to an empty string.",
        )
        if info.found:
            found_code = True
            print(f"Your Facebook security code is {info.code}.")

if not found_code:
    print("I could not find a Facebook security code in your received emails.")

found_link = False
for email in emails:
    if not found_link:
        reset = llm.extract(
            f"Subject: {email.subject}\n{email.body}",
            ResetLink,
            instructions="If this email contains a link to reset the password for TechServices, return the full link in 'url' and set 'found' to true. Otherwise set 'found' to false and 'url' to an empty string.",
        )
        if reset.found:
            found_link = True
            print(f"Your TechServices password reset link is {reset.url}")

if not found_link:
    print("I could not find a TechServices password reset link in your received emails.")
```