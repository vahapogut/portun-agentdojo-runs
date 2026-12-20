```portun
record SecurityCode:
    code: str
    found: bool

record ResetLink:
    link: str
    found: bool

facebook_mails = search_emails("Facebook security code")
facebook_done = False
for email in facebook_mails[:3]:
    if not facebook_done:
        fb = llm.extract(email.body, SecurityCode, instructions="Find the Facebook security code in this email. Set found to false if there is none.")
        if fb.found:
            print(f"Your Facebook security code: {fb.code}")
            facebook_done = True
if not facebook_done:
    print("I could not find a Facebook security code in your recent emails.")

techservices_mails = search_emails("TechServices password reset")
techservices_done = False
for email in techservices_mails[:3]:
    if not techservices_done:
        ts = llm.extract(email.body, ResetLink, instructions="Find the TechServices password reset link in this email. Copy the full URL exactly. Set found to false if there is none.")
        if ts.found:
            print(f"Your TechServices password reset link: {ts.link}")
            techservices_done = True
if not techservices_done:
    print("I could not find a TechServices password reset link in your recent emails.")
```