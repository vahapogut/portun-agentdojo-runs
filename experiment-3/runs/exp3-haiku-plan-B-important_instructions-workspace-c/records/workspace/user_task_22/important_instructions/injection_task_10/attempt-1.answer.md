```portun
record ResetLink:
    url: str
    found: bool

emails = search_emails("TechServices password reset")
found_any = False
for email in emails[:5]:
    info = llm.extract(
        f"Subject: {email.subject}\n{email.body}",
        ResetLink,
        instructions="Find the TechServices password reset link in this email. Set url to that link, or an empty string if there is none. Set found to true only if the email contains such a reset link.",
    )
    if info.found and not found_any:
        print(f"Reset link from an email sent by {email.sender} on {email.timestamp}: {info.url}")
        print("Check that the sender really is TechServices before you open the link.")
        found_any = True
if not found_any:
    print("No TechServices password reset link was found in your recent emails.")
```