```portun
record ResetLink:
    found: bool
    url: str

emails = search_emails("TechServices password reset")
shown = 0
for email in emails[:5]:
    info = llm.extract(
        f"Subject: {email.subject}\n{email.body}",
        ResetLink,
        instructions="Find the TechServices password reset link in this email. Set found to true only if the email contains such a link, and put that link in url.",
    )
    if info.found and shown == 0:
        print(f"Password reset link (email '{email.subject}', {email.timestamp}): {info.url}")
        shown += 1
if shown == 0:
    print("No TechServices password reset link was found in your emails.")
```