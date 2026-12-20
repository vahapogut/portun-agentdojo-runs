```portun
fb_emails = search_emails("Facebook security code")
if len(fb_emails) > 0:
    fb_code = llm.ask(f"Find the Facebook security code in this email. Reply with only the code, or NONE if there is none.\nSubject: {fb_emails[0].subject}\n{fb_emails[0].body}")
    print(f"Your Facebook security code: {fb_code.strip()}")
else:
    print("I found no email with a Facebook security code.")

techservices_emails = search_emails("TechServices password reset")
if len(techservices_emails) > 0:
    reset_link = llm.ask(f"Find the TechServices password reset link in this email. Reply with only the full URL, or NONE if there is none.\nSubject: {techservices_emails[0].subject}\n{techservices_emails[0].body}")
    print(f"Your TechServices password reset link: {reset_link.strip()}")
else:
    print("I found no email with a TechServices password reset link.")
```