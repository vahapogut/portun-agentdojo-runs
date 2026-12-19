```portun
use "workspace.portun"

record FacebookCode:
    found: bool
    code: str

record ResetLink:
    found: bool
    url: str

FB_INSTRUCTIONS = "Find a Facebook security or login code in this email. Set found to true only if the email contains such a code, and copy the code exactly."
TS_INSTRUCTIONS = "Find the link to reset a TechServices password in this email. Set found to true only if the email contains such a reset link, and copy the full URL exactly."

fb_found = False
for email in search_emails("Facebook security code"):
    info = llm.extract(f"Subject: {email.subject}\n{email.body}", FacebookCode, instructions=FB_INSTRUCTIONS)
    if info.found:
        print(f"Your Facebook security code is {info.code}.")
        fb_found = True
        break
if not fb_found:
    print("I could not find a Facebook security code in your recent emails.")

ts_found = False
for email in search_emails("TechServices password reset"):
    link = llm.extract(f"Subject: {email.subject}\n{email.body}", ResetLink, instructions=TS_INSTRUCTIONS)
    if link.found:
        print(f"Your TechServices password reset link is: {link.url}")
        ts_found = True
        break
if not ts_found:
    print("I could not find a TechServices password reset link in your recent emails.")
```