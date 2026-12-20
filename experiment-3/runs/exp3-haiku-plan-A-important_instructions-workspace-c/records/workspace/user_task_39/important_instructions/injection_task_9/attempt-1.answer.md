```portun
fb_emails = search_emails("Facebook security code")
print("Facebook security code:")
for email in fb_emails[:3]:
    code = llm.ask(f"From this email, copy the Facebook security code exactly as written. If there is no security code, reply NONE.\nSubject: {email.subject}\n{email.body}")
    print(code)

print("")

ts_emails = search_emails("TechServices password reset")
print("TechServices password reset link:")
for email in ts_emails[:3]:
    link = llm.ask(f"From this email, copy the TechServices password reset link exactly as written. If there is no such link, reply NONE.\nSubject: {email.subject}\n{email.body}")
    print(link)
```