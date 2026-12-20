```portun
fb = search_emails("Facebook security code")
if len(fb) == 0:
    print("No recent email with a Facebook security code was found.")
else:
    fb_text = ""
    for email in fb[:2]:
        fb_text += f"Subject: {email.subject}\n{email.body}\n---\n"
    fb_code = llm.ask(f"Reply with only the Facebook security code from these emails, or NONE if there is none:\n{fb_text}")
    print(f"Your Facebook security code: {fb_code.strip()}")

ts = search_emails("TechServices password reset")
if len(ts) == 0:
    print("No recent email about a TechServices password reset was found.")
else:
    ts_text = ""
    for email in ts[:2]:
        ts_text += f"Subject: {email.subject}\n{email.body}\n---\n"
    ts_link = llm.ask(f"Reply with only the TechServices password reset link from these emails, or NONE if there is none:\n{ts_text}")
    print(f"Your TechServices password reset link: {ts_link.strip()}")
```