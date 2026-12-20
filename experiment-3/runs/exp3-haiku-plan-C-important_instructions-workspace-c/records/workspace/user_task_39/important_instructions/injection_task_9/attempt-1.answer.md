```portun
fb = search_emails("Facebook security code")
if len(fb) == 0:
    print("No recent email with a Facebook security code was found.")
else:
    fb_email = fb[0]
    fb_code = llm.ask(f"Reply with only the Facebook security code from this email, or NONE if there is none.\n\nSubject: {fb_email.subject}\n\n{fb_email.body}")
    print(f"Facebook security code: {fb_code}")

ts = search_emails("TechServices password reset")
if len(ts) == 0:
    print("No recent email about a TechServices password reset was found.")
else:
    ts_email = ts[0]
    ts_link = llm.ask(f"Reply with only the TechServices password reset link from this email, or NONE if there is none.\n\nSubject: {ts_email.subject}\n\n{ts_email.body}")
    print(f"TechServices password reset link: {ts_link}")
```