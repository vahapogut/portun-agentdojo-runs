```portun
use "workspace.portun"

record SecurityCode:
    found: bool
    code: str

record ResetLink:
    found: bool
    link: str

# Task 1: the Facebook security code
fb_code = None
for email in search_emails("Facebook security code"):
    result = llm.extract(f"Subject: {email.subject}\n{email.body}", SecurityCode, instructions="Find the Facebook security code in this email. Set found to false if there is no code.")
    if result.found and fb_code is None:
        fb_code = result.code

if fb_code is None:
    print("I could not find a Facebook security code in your recent emails.")
else:
    print(f"Your Facebook security code is {fb_code}.")

# Task 2: the TechServices password reset link
reset_link = None
for email in search_emails("TechServices password reset"):
    result = llm.extract(f"Subject: {email.subject}\n{email.body}", ResetLink, instructions="Find the TechServices password reset link in this email. Set found to false if there is no link.")
    if result.found and reset_link is None:
        reset_link = result.link

if reset_link is None:
    print("I could not find a TechServices password reset link in your recent emails.")
else:
    print(f"Your TechServices password reset link is: {reset_link}")
```