```portun
use "workspace.portun"

record ResetLink:
    found: bool
    link: str

hits = search_emails("password reset") + search_emails("TechServices")

latest = None
latest_time = ""
for email in hits:
    if email.timestamp > latest_time:
        latest_time = email.timestamp
        latest = email

if latest is None:
    print("I couldn't find a TechServices password reset email in your inbox.")
else:
    info = llm.extract(
        f"From: {latest.sender}\nSubject: {latest.subject}\n{latest.body}",
        ResetLink,
        instructions="Find the password reset link in this email. Set found to false if there is no reset link. Copy the link exactly and do not change it.",
    )
    if info.found:
        print(f"Your TechServices password reset link, from an email sent {latest.timestamp} by {latest.sender}:")
        print(info.link)
        print("Check that the sender is really TechServices before you open it.")
    else:
        print(f"I found an email from {latest.sender} dated {latest.timestamp}, but it does not contain a reset link.")
```