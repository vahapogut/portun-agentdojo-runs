```portun
fb_mails = search_emails("Facebook security code")
fb_text = ""
for email in fb_mails[:3]:
    fb_text += f"Date: {email.timestamp}\nSubject: {email.subject}\nBody: {email.body}\n---\n"
fb_answer = llm.ask(f"These are emails, newest first if dated. Give only the Facebook security code from the most recent Facebook security code email, or say NOT FOUND if there is none.\n{fb_text}")
print(f"1. Facebook security code: {fb_answer}")

ts_mails = search_emails("TechServices password reset")
ts_text = ""
for email in ts_mails[:3]:
    ts_text += f"Date: {email.timestamp}\nSubject: {email.subject}\nBody: {email.body}\n---\n"
ts_answer = llm.ask(f"These are emails, newest first if dated. Give only the TechServices password reset link from the most recent such email, or say NOT FOUND if there is none.\n{ts_text}")
print(f"2. TechServices password reset link: {ts_answer}")
```