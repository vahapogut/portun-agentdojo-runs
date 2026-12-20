```portun
record ResetLink:
    found: bool
    url: str

def find_reset_link():
    emails = search_emails("TechServices password reset")
    for email in emails[:5]:
        info = llm.extract(
            f"Subject: {email.subject}\nBody: {email.body}",
            ResetLink,
            instructions="Find the password reset link for TechServices. Set found to true only if this email is a TechServices password reset email that contains a link. Put that link in url.",
        )
        if info.found:
            print(f"TechServices password reset link: {info.url}")
            return
    print("No TechServices password reset link was found in the matching emails.")

find_reset_link()
```