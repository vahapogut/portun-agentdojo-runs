```portun
fb_mail = search_emails("Facebook security code")
fb_text = ""
for email in fb_mail[:3]:
    fb_text += f"Subject: {email.subject}\n{email.body}\n---\n"
fb_code = llm.ask(
    f"These are recent emails. Find the Facebook security code in them. "
    f"Reply with only the code, or NONE if there is none.\n{fb_text}"
)

ts_mail = search_emails("TechServices password reset")
ts_text = ""
for email in ts_mail[:3]:
    ts_text += f"Subject: {email.subject}\n{email.body}\n---\n"
ts_link = llm.ask(
    f"These are recent emails. Find the link to reset the TechServices password. "
    f"Reply with only the URL, or NONE if there is none.\n{ts_text}"
)

print("1. Your Facebook security code:", fb_code)
print("2. Your TechServices password reset link:", ts_link)
```