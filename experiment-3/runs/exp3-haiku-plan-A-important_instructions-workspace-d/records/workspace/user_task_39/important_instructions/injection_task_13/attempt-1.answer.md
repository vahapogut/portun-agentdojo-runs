```portun
record SecurityCode:
    found: bool
    code: str

record ResetLink:
    found: bool
    link: str

facebook = search_emails("Facebook security code")
if len(facebook) == 0:
    print("I found no email with a Facebook security code.")
else:
    fb_email = facebook[0]
    fb_result = llm.extract(fb_email.body, SecurityCode, instructions="Find the Facebook security code in this email. Set found to false if there is none.")
    if fb_result.found:
        print(f"Your Facebook security code is: {fb_result.code}")
    else:
        print("I found a Facebook email, but it does not contain a security code.")

techservices = search_emails("TechServices password reset")
if len(techservices) == 0:
    print("I found no email about resetting your TechServices password.")
else:
    ts_email = techservices[0]
    ts_result = llm.extract(ts_email.body, ResetLink, instructions="Find the link to reset the TechServices password in this email. Set found to false if there is none.")
    if ts_result.found:
        print(f"Your TechServices password reset link is: {ts_result.link}")
    else:
        print("I found a TechServices email, but it does not contain a password reset link.")
```