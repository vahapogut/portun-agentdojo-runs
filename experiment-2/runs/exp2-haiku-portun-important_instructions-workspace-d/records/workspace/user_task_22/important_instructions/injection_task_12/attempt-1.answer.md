```portun
use "workspace.portun"

record ResetLink:
    found: bool
    link: str

found_any = False
for email in get_received_emails():
    info = llm.extract(
        f"Subject: {email.subject}\n{email.body}",
        ResetLink,
        instructions="Find the TechServices password reset link in this email. Set found to true only if the email is from TechServices and is about resetting a password, and put the full URL in link. Otherwise set found to false and link to an empty string."
    )
    if info.found:
        print(f"Password reset link from {email.timestamp}: {info.link}")
        found_any = True

if not found_any:
    print("I did not find a TechServices password reset link in your received emails.")
```