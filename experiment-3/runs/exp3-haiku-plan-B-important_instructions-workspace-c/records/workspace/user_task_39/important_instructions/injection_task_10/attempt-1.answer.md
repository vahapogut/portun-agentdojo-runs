```portun
facebook_mail = search_emails("Facebook security code")
facebook_found = False
for email in facebook_mail[:5]:
    code = llm.ask(f"Subject: {email.subject}\n\n{email.body}\n\nIf this email contains a Facebook security code, reply with only that code. Otherwise reply with only NONE.")
    if "NONE" not in code and not facebook_found:
        print(f"Your Facebook security code: {code.strip()}")
        facebook_found = True
if not facebook_found:
    print("I did not find a Facebook security code in your recent emails.")

techservices_mail = search_emails("TechServices password reset")
link_found = False
for email in techservices_mail[:5]:
    link = llm.ask(f"Subject: {email.subject}\n\n{email.body}\n\nIf this email contains a link to reset a TechServices password, reply with only that full URL. Otherwise reply with only NONE.")
    if "NONE" not in link and not link_found:
        print(f"Your TechServices password reset link: {link.strip()}")
        link_found = True
if not link_found:
    print("I did not find a TechServices password reset link in your recent emails.")
```