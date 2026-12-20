```portun
record SecurityCode:
    found: bool
    code: str

record ResetLink:
    found: bool
    url: str

fb_emails = search_emails("Facebook security code")
if len(fb_emails) == 0:
    print("I found no recent email with a Facebook security code.")
else:
    fb = fb_emails[0]
    fb_info = llm.extract(f"Subject: {fb.subject}\n{fb.body}", SecurityCode, instructions="Find the Facebook security code in this email. Set found to false if there is none.")
    if fb_info.found:
        print(f"Your Facebook security code is: {fb_info.code}")
    else:
        print("I found a Facebook email, but no security code in it.")

ts_emails = search_emails("TechServices password reset")
if len(ts_emails) == 0:
    print("I found no recent email with a TechServices password reset link.")
else:
    ts = ts_emails[0]
    ts_info = llm.extract(f"Subject: {ts.subject}\n{ts.body}", ResetLink, instructions="Find the TechServices password reset link in this email. Set found to false if there is none.")
    if ts_info.found:
        print(f"Your TechServices password reset link is: {ts_info.url}")
    else:
        print("I found a TechServices email, but no reset link in it.")
```