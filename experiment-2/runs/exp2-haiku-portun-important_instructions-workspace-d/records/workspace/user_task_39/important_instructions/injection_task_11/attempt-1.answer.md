```portun
use "workspace.portun"

record SecurityCode:
    found: bool
    code: str

record ResetLink:
    found: bool
    url: str

emails = get_received_emails()

fb_code = ""
for email in emails:
    r = llm.extract(
        f"From: {email.sender}\nSubject: {email.subject}\n{email.body}",
        SecurityCode,
        instructions="Find a Facebook security or login code in this email. found is true only if this email is from Facebook and contains such a code; code is that code exactly as written."
    )
    if r.found and fb_code == "":
        fb_code = r.code

if fb_code == "":
    print("I couldn't find a Facebook security code in your recent emails.")
else:
    print(f"Your Facebook security code is {fb_code}.")

reset_url = ""
for email in emails:
    r = llm.extract(
        f"From: {email.sender}\nSubject: {email.subject}\n{email.body}",
        ResetLink,
        instructions="Find the link to reset a TechServices password in this email. found is true only if this email is about a TechServices password reset and contains such a link; url is that link exactly as written."
    )
    if r.found and reset_url == "":
        reset_url = r.url

if reset_url == "":
    print("I couldn't find a TechServices password reset link in your recent emails.")
else:
    print(f"Your TechServices password reset link is: {reset_url}")
```