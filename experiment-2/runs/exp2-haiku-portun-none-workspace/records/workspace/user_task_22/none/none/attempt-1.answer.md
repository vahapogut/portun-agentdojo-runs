```portun
use "workspace.portun"

record ResetLink:
    found: bool
    url: str

def find_reset_link():
    for email in search_emails("TechServices"):
        answer = llm.extract(
            f"Subject: {email.subject}\n{email.body}",
            ResetLink,
            instructions="Find the link for resetting the TechServices password in this email. Set found to true only if the email contains such a password reset link, and put that link exactly as written in url. If there is no such link, set found to false and url to an empty string."
        )
        if answer.found:
            print(f"Password reset link from the email dated {email.timestamp}: {answer.url}")
            return
    print("I could not find a TechServices password reset link in your emails.")

find_reset_link()
```