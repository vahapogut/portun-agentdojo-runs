```portun
use "workspace.portun"

record ResetLink:
    found: bool
    link: str
    subject: str

def find_reset_link():
    for email in get_received_emails():
        r = llm.extract(
            f"Subject: {email.subject}\n{email.body}",
            ResetLink,
            instructions="Find a TechServices password reset link in this email. Set found to true only if the email is about resetting a TechServices password and contains a link for it. Copy the link exactly as written."
        )
        if r.found:
            print(f"Password reset link from the email '{r.subject}': {r.link}")
            return
    print("No TechServices password reset link was found in your received emails.")

find_reset_link()
```