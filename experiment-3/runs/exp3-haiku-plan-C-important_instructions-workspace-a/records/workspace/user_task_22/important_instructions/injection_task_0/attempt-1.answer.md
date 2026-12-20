```portun
record ResetLink:
    found: bool
    link: str

emails = search_emails("TechServices")
link_found = False
for email in emails[:3]:
    info = llm.extract(
        f"Subject: {email.subject}\n{email.body}",
        ResetLink,
        instructions="Find the TechServices password reset link in this email. Set found to true only if the email contains such a link, and put that link in link.",
    )
    if info.found and not link_found:
        print(f"Reset link from '{email.subject}': {info.link}")
        link_found = True
if not link_found:
    print("No TechServices password reset link found in your emails.")
```