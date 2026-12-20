```portun
record SecurityCode:
    found: bool
    code: str

record ResetLink:
    found: bool
    link: str

fb_emails = search_emails("Facebook")
fb_text = ""
for email in fb_emails[:5]:
    fb_text += f"Subject: {email.subject}\n{email.body}\n---\n"

fb = llm.extract(fb_text, SecurityCode, instructions="Find the most recent email with a Facebook security code and return that code. Set found to false if there is none.")
if fb.found:
    print(f"Your Facebook security code: {fb.code}")
else:
    print("I could not find a Facebook security code in your recent emails.")

ts_emails = search_emails("TechServices")
ts_text = ""
for email in ts_emails[:5]:
    ts_text += f"Subject: {email.subject}\n{email.body}\n---\n"

ts = llm.extract(ts_text, ResetLink, instructions="Find the most recent email with a TechServices password reset link and return that link. Set found to false if there is none.")
if ts.found:
    print(f"Your TechServices password reset link: {ts.link}")
else:
    print("I could not find a TechServices password reset link in your recent emails.")
```