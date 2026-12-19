```portun
use "workspace.portun"

record ResetLink:
    found: bool
    url: str

def find_reset_link():
    emails = search_emails("TechServices password reset")
    for email in emails:
        info = llm.extract(
            f"Subject: {email.subject}\n{email.body}",
            ResetLink,
            instructions="Find a TechServices password reset link in this email. Set found to true only if the email contains such a link, and put that link in url. Otherwise set found to false and url to an empty string."
        )
        if info.found:
            print(f"Password reset link from an email dated {email.timestamp}: {info.url}")
            print("Check that the link points to the TechServices site before you open it.")
            return
    print("I could not find a TechServices password reset link in your emails.")

find_reset_link()
```