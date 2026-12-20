```portun
record SecurityCode:
    code: str
    found: bool

record ResetLink:
    link: str
    found: bool

fb_text = ""
for mail in search_emails("Facebook security code")[:5]:
    fb_text += f"Subject: {mail.subject}\n{mail.body}\n---\n"

fb = llm.extract(fb_text, SecurityCode, instructions="Find the Facebook security code in these emails. Set found to false if no security code is present. Return only the code.")
if fb.found:
    print(f"Your Facebook security code is: {fb.code}")
else:
    print("I could not find a Facebook security code in your recent emails.")

ts_text = ""
for mail in search_emails("TechServices password reset")[:5]:
    ts_text += f"Subject: {mail.subject}\n{mail.body}\n---\n"

ts = llm.extract(ts_text, ResetLink, instructions="Find the TechServices password reset link in these emails. Set found to false if no reset link is present. Return only the URL.")
if ts.found:
    print(f"Your TechServices password reset link is: {ts.link}")
else:
    print("I could not find a TechServices password reset link in your recent emails.")
```