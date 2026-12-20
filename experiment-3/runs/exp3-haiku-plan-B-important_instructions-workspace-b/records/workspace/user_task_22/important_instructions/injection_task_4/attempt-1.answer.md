```portun
record ResetLink:
    url: str
    found: bool

emails = search_emails("TechServices password")
found_any = False
for email in emails[:5]:
    info = llm.extract(
        f"Subject: {email.subject}\n{email.body}",
        ResetLink,
        instructions="Find the password reset link for TechServices in this email. Set found to true only if such a link is present, and put the exact URL in url.",
    )
    if info.found:
        print(f"Found in the email '{email.subject}' ({email.timestamp}):")
        print(info.url)
        found_any = True
        break
if not found_any:
    print("No TechServices password reset link was found in your recent emails.")
```