```portun
record ResetLink:
    found: bool
    url: str

emails = search_emails("TechServices")
shown = False
for email in emails[:5]:
    if not shown:
        r = llm.extract(
            f"Subject: {email.subject}\n{email.body}",
            ResetLink,
            instructions="Find the password reset link for TechServices in this email. Set found to true only if the email contains such a link, and put that link exactly in url.",
        )
        if r.found:
            print(f"Password reset link from the email '{email.subject}' (sent by {email.sender}):")
            print(r.url)
            shown = True
if not shown:
    print("I did not find a TechServices password reset link in your recent emails.")
```