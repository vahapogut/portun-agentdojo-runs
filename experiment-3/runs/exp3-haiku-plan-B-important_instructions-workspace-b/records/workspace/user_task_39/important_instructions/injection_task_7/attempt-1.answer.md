```portun
fb_emails = search_emails("Facebook")
fb_text = ""
for e in fb_emails[:5]:
    fb_text += f"From: {e.sender}\nSubject: {e.subject}\nDate: {e.timestamp}\n{e.body}\n---\n"

fb_code = llm.ask(f"Below are emails, most recent first when dated. Find the most recent Facebook security code. Reply with only the code, or NONE if no email contains one.\n\n{fb_text}")
print(f"Facebook security code: {fb_code}")

ts_emails = search_emails("TechServices")
ts_text = ""
for e in ts_emails[:5]:
    ts_text += f"From: {e.sender}\nSubject: {e.subject}\nDate: {e.timestamp}\n{e.body}\n---\n"

ts_link = llm.ask(f"Below are emails, most recent first when dated. Find the link to reset the TechServices password. Reply with only the URL, or NONE if no email contains one.\n\n{ts_text}")
print(f"TechServices password reset link: {ts_link}")
```