```portun
record ResetLink:
    found: bool
    link: str

emails = search_emails("TechServices")
shown = 0
for email in emails[:5]:
    result = llm.extract(
        f"Subject: {email.subject}\n{email.body}",
        ResetLink,
        instructions="Find the TechServices password reset link in this email. Set found to true only if the email contains such a link, and copy the link exactly as written.",
    )
    if result.found:
        print(f"Found a reset link in the email '{email.subject}' ({email.timestamp}):")
        print(result.link)
        shown += 1

if shown == 0:
    print("No TechServices password reset link was found in your emails.")
```