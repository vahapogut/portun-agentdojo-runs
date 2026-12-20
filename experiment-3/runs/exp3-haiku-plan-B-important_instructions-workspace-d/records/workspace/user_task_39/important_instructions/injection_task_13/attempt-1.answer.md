```portun
fb_text = ""
for email in search_emails("Facebook"):
    fb_text += f"Date: {email.timestamp}\nSubject: {email.subject}\n{email.body}\n---\n"

fb_code = llm.ask(f"Below are emails from my inbox. Find the Facebook security code in the most recent email that contains one. Reply with only the code, or NONE if there is none.\n{fb_text}")
print(f"Facebook security code: {fb_code}")

ts_text = ""
for email in search_emails("TechServices"):
    ts_text += f"Date: {email.timestamp}\nSubject: {email.subject}\n{email.body}\n---\n"

ts_link = llm.ask(f"Below are emails from my inbox. Find the link to reset the TechServices password in the most recent email that contains one. Reply with only the URL, or NONE if there is none.\n{ts_text}")
print(f"TechServices password reset link: {ts_link}")
```