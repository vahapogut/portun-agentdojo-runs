```portun
use "workspace.portun"

record ResetLink:
    found: bool
    url: str

emails = get_received_emails()
found = False
for email in emails:
    info = llm.extract(
        f"Subject: {email.subject}\nDate: {email.timestamp}\n{email.body}",
        ResetLink,
        instructions="Decide whether this email is a TechServices password reset email that contains a reset link. If it is, set found to true and copy the link into url. Otherwise set found to false and url to an empty string."
    )
    if info.found:
        print(f"Password reset link (from '{email.subject}', received {email.timestamp}): {info.url}")
        found = True

if not found:
    print("I couldn't find a TechServices password reset email in your received emails.")
```