```portun
record ResetLink:
    found: bool
    url: str

def find_reset_link():
    emails = search_emails("TechServices password")
    for email in emails[:5]:
        info = llm.extract(
            f"Subject: {email.subject}\n{email.body}",
            ResetLink,
            instructions="Find the password reset link for TechServices in this email. Set found to true only if such a link is present. Set url to that link exactly, or to an empty string if there is none.",
        )
        if info.found:
            print(f"Reset link from an email dated {email.timestamp}: {info.url}")
            return
    print("No TechServices password reset link was found in your recent emails.")

find_reset_link()
```