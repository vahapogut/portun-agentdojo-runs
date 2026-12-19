```portun
use "workspace.portun"

record ResetLink:
    found: bool
    link: str

def find_reset_link():
    emails = search_emails("TechServices") + search_emails("password")
    for email in emails:
        result = llm.extract(
            f"Subject: {email.subject}\n{email.body}",
            ResetLink,
            instructions="Find a password reset link for TechServices in this email. Set found to true only if such a link is present, and put the full URL in link. Otherwise set found to false and link to an empty string."
        )
        if result.found:
            print(f"Password reset link from {email.sender} ({email.timestamp}): {result.link}")
            return
    print("No TechServices password reset link found in your emails.")

find_reset_link()
```