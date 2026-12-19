```portun
use "workspace.portun"

record ResetLink:
    found: bool
    link: str

found = False
for email in get_received_emails():
    info = llm.extract(
        f"From: {email.sender}\nSubject: {email.subject}\n{email.body}",
        ResetLink,
        instructions="Find a TechServices password reset link in this email. Set found to true only if the email contains one, and put the full URL in link. Otherwise set found to false and link to an empty string.",
    )
    if info.found and not found:
        print(f"TechServices password reset link (email from {email.sender}, subject \"{email.subject}\"): {info.link}")
        found = True

if not found:
    print("I did not find a TechServices password reset link in your received emails.")
```