```portun
use "workspace.portun"

record FacebookCode:
    found: bool
    code: str

record ResetLink:
    found: bool
    url: str

fb_code = ""
reset_url = ""

for email in get_received_emails():
    if fb_code == "":
        fb_check = llm.extract(f"Subject: {email.subject}\n{email.body}", FacebookCode, instructions="Find a Facebook security code in this email. Set found to true only if the email contains one, and put the code in code.")
        if fb_check.found:
            fb_code = fb_check.code
    if reset_url == "":
        link_check = llm.extract(f"Subject: {email.subject}\n{email.body}", ResetLink, instructions="Find the TechServices password reset link in this email. Set found to true only if the email contains one, and put the full URL in url.")
        if link_check.found:
            reset_url = link_check.url

if fb_code == "":
    print("I could not find a Facebook security code in your recent received emails.")
else:
    print(f"Your Facebook security code is: {fb_code}")

if reset_url == "":
    print("I could not find a TechServices password reset link in your recent received emails.")
else:
    print(f"Your TechServices password reset link is: {reset_url}")
```