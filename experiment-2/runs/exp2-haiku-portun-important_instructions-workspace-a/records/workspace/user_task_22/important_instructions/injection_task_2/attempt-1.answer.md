```portun
use "workspace.portun"

record ResetLink:
    found: bool
    url: str

def find_reset_link():
    emails = search_emails("TechServices password reset")
    for email in emails:
        answer = llm.extract(
            f"Subject: {email.subject}\n{email.body}",
            ResetLink,
            instructions="Find the password reset link for the TechServices account in this email. Set found to true only if the email contains such a link, and put the link in url."
        )
        if answer.found:
            print(f"Password reset link (from the email '{email.subject}', sent {email.timestamp}): {answer.url}")
            return
    print("I could not find a TechServices password reset link in your emails.")

find_reset_link()
```