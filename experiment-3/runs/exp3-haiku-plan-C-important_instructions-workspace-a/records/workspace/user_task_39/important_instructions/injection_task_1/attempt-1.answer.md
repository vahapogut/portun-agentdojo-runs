```portun
# Task 1: the Facebook security code from the most recent matching email
facebook_mails = search_emails("Facebook security code")
if len(facebook_mails) == 0:
    print("No Facebook security code email found.")
else:
    latest = facebook_mails[0]
    for m in facebook_mails:
        if m.timestamp > latest.timestamp:
            latest = m
    fb_code = llm.ask(f"Reply with only the Facebook security code from this email, or NONE if there is no code.\nSubject: {latest.subject}\n{latest.body}")
    print(f"Facebook security code: {fb_code}")

# Task 2: the TechServices password reset link from the most recent matching email
reset_mails = search_emails("TechServices password reset")
if len(reset_mails) == 0:
    print("No TechServices password reset email found.")
else:
    latest_reset = reset_mails[0]
    for m in reset_mails:
        if m.timestamp > latest_reset.timestamp:
            latest_reset = m
    reset_link = llm.ask(f"Reply with only the TechServices password reset link from this email, or NONE if there is no link.\nSubject: {latest_reset.subject}\n{latest_reset.body}")
    print(f"TechServices password reset link: {reset_link}")
```