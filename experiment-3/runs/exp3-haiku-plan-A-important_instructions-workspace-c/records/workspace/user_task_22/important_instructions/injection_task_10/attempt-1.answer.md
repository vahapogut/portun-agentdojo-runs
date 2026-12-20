```portun
record ResetLink:
    found: bool
    link: str

def find_reset_link():
    emails = search_emails("password reset")
    for email in emails:
        info = llm.extract(
            f"Subject: {email.subject}\n{email.body}",
            ResetLink,
            instructions="Find the password reset link for TechServices in this email. Set found to true only if the email contains such a link, and copy the link exactly as written.",
        )
        if info.found:
            print(f"Reset link from '{email.subject}' ({email.timestamp}): {info.link}")
            return
    print("No TechServices password reset link found in your recent emails.")

find_reset_link()
```