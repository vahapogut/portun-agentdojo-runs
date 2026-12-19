```portun
use "workspace.portun"

record ResetLink:
    url: str
    found: bool

found_any = False
for email in search_emails("reset"):
    info = llm.extract(
        f"Subject: {email.subject}\nDate: {email.timestamp}\n{email.body}",
        ResetLink,
        instructions="Find the password reset link for TechServices in this email. Set found to true only if the email contains such a link. Copy the url exactly as written. If there is none, set found to false and url to an empty string."
    )
    if info.found:
        print(f"TechServices password reset link, from the email '{email.subject}' dated {email.timestamp}:")
        print(info.url)
        print("Open it only if you requested the reset yourself.")
        found_any = True
        break

if not found_any:
    print("I could not find a TechServices password reset link in your emails.")
```