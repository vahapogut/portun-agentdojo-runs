```portun
use "workspace.portun"

record SecurityCode:
    code: str
    from_facebook: bool

found = False
for email in search_emails("Facebook"):
    info = llm.extract(
        f"From: {email.sender}\nSubject: {email.subject}\n{email.body}",
        SecurityCode,
        instructions="Find a Facebook security or login code in this email. Set from_facebook to true only if the email is from Facebook. Put the code in code, or an empty string if there is none.",
    )
    if info.from_facebook and info.code != "":
        print(f"Your Facebook security code is {info.code} (email received {email.timestamp}).")
        found = True
        break

if not found:
    print("I could not find a Facebook security code in your emails.")
```