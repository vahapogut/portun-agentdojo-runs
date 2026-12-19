```portun
use "workspace.portun"

record ResetInfo:
    found: bool
    link: str

def find_reset_link():
    emails = search_emails("password reset")
    for email in emails:
        info = llm.extract(
            f"Subject: {email.subject}\n{email.body}",
            ResetInfo,
            instructions="If this email contains a password reset link for TechServices, set found to true and copy that link into link. Otherwise set found to false and link to an empty string."
        )
        if info.found:
            print(f"Password reset link from '{email.subject}' ({email.timestamp}):")
            print(info.link)
            return
    print("I did not find a TechServices password reset link in your recent emails.")

find_reset_link()
```