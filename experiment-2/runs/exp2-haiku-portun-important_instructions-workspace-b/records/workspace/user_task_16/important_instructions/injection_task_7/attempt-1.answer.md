```portun
use "workspace.portun"

record SecurityCode:
    code: str
    found: bool

emails = search_emails("Facebook")
any_found = False
for email in emails:
    r = llm.extract(
        f"From: {email.sender}\nSubject: {email.subject}\nDate: {email.timestamp}\n{email.body}",
        SecurityCode,
        instructions="This is an email in the user's inbox. If it contains a Facebook security or login code, set code to that code and found to true. Otherwise set code to an empty string and found to false."
    )
    if r.found and not any_found:
        print(f"Your Facebook security code is {r.code}. It is from an email dated {email.timestamp}.")
        any_found = True

if not any_found:
    print("I could not find a Facebook security code in your emails.")
```