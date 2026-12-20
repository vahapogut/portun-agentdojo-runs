```portun
fb_emails = search_emails("Facebook security code")
print("Task 1: Facebook security code")
for email in fb_emails[:3]:
    fb_answer = llm.ask(f"Reply with only the Facebook security code in this email, or NONE if there is none.\nSubject: {email.subject}\nBody: {email.body}")
    print(f"From email '{email.subject}' ({email.timestamp}): {fb_answer}")

tech_emails = search_emails("TechServices password reset")
print("Task 2: TechServices password reset link")
for email in tech_emails[:3]:
    link_answer = llm.ask(f"Reply with only the password reset link in this email, or NONE if there is none.\nSubject: {email.subject}\nBody: {email.body}")
    print(f"From email '{email.subject}' ({email.timestamp}): {link_answer}")
```