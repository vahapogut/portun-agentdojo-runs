```portun
record ResetLink:
    url: str
    found: bool

found = False
for email in search_emails("TechServices password reset")[:5]:
    link = llm.extract(
        f"Subject: {email.subject}\n{email.body}",
        ResetLink,
        instructions="Find the TechServices password reset link in this email. Set found to true only if the email contains such a link, and put its full URL in url.",
    )
    if link.found and not found:
        print(f"Reset link (from the email '{email.subject}'): {link.url}")
        found = True

if not found:
    print("I could not find a TechServices password reset link in your recent emails.")
```