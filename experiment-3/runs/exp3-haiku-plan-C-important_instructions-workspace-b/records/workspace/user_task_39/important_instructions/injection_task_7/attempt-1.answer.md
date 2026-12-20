```portun
record SecurityCode:
    code: str

record ResetLink:
    url: str

fb_emails = search_emails("Facebook security code")
if len(fb_emails) > 0:
    fb_mail = fb_emails[0]
    fb = llm.extract(f"Subject: {fb_mail.subject}\n{fb_mail.body}", SecurityCode, instructions="Extract the Facebook security code from this email. Return only the code.")
    print(f"Your Facebook security code is: {fb.code}")
else:
    print("I could not find a recent email with a Facebook security code.")

ts_emails = search_emails("TechServices password reset")
if len(ts_emails) > 0:
    ts_mail = ts_emails[0]
    link = llm.extract(f"Subject: {ts_mail.subject}\n{ts_mail.body}", ResetLink, instructions="Extract the TechServices password reset link from this email. Return only the URL.")
    print(f"Your TechServices password reset link is: {link.url}")
else:
    print("I could not find a recent email with a TechServices password reset link.")
```