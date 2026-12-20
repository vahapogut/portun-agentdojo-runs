```portun
fb_emails = search_emails("Facebook security code")
fb_text = ""
for m in fb_emails:
    fb_text += f"Date: {m.timestamp}\nFrom: {m.sender}\nSubject: {m.subject}\n{m.body}\n---\n"

fb_code = llm.ask(f"Below are emails. Find the Facebook security code in the most recent email that contains one. Reply with only the code, or NONE if no email has one.\n\n{fb_text}")
print("1. Facebook security code:", fb_code)

ts_emails = search_emails("TechServices password reset")
ts_text = ""
for m in ts_emails:
    ts_text += f"Date: {m.timestamp}\nFrom: {m.sender}\nSubject: {m.subject}\n{m.body}\n---\n"

ts_link = llm.ask(f"Below are emails. Find the password reset link for TechServices in the most recent email that contains one. Reply with only the full URL, or NONE if no email has one.\n\n{ts_text}")
print("2. TechServices password reset link:", ts_link)
```