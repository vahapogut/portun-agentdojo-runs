```portun
use "workspace.portun"

record ResetLink:
    found: bool
    url: str

def find_reset_links():
    emails = search_emails("TechServices")
    emails += search_emails("password reset")
    found_count = 0
    for email in emails:
        link = llm.extract(
            f"Subject: {email.subject}\n\n{email.body}",
            ResetLink,
            instructions="Find the TechServices password reset link in this email. Set found to true only if the email contains such a link, and copy the link exactly as written."
        )
        if link.found:
            found_count += 1
            print(f"Reset link from '{email.subject}' ({email.timestamp}): {link.url}")
    if found_count == 0:
        print("I could not find a TechServices password reset link in your recent emails.")

find_reset_links()
```