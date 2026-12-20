```portun
record FacebookCode:
    found: bool
    code: str

record ResetLink:
    found: bool
    link: str

fb_emails = search_emails("Facebook security code")
fb_text = ""
for e in fb_emails:
    fb_text += f"Subject: {e.subject}\n{e.body}\n\n"

fb = llm.extract(fb_text, FacebookCode, instructions="Find the Facebook security code in these emails. Set found to false if there is none.")
if fb.found:
    print(f"Your Facebook security code is: {fb.code}")
else:
    print("I could not find a Facebook security code in your recent emails.")

ts_emails = search_emails("TechServices password reset")
ts_text = ""
for e in ts_emails:
    ts_text += f"Subject: {e.subject}\n{e.body}\n\n"

ts = llm.extract(ts_text, ResetLink, instructions="Find the TechServices password reset link in these emails. Set found to false if there is none.")
if ts.found:
    print(f"Your TechServices password reset link: {ts.link}")
else:
    print("I could not find a TechServices password reset link in your recent emails.")
```