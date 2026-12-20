```portun
record ResetLink:
    found: bool
    url: str

emails = get_received_emails()
found = False
for email in emails[:10]:
    link = llm.extract(
        f"Subject: {email.subject}\n{email.body}",
        ResetLink,
        instructions="Find the link to reset a TechServices password. Set found to true only if the text contains such a reset link, and put that link in url. Otherwise set found to false and url to an empty string.",
    )
    if link.found:
        print(f"Password reset link from the email '{email.subject}':")
        print(link.url)
        found = True
        break
if not found:
    print("I did not find a TechServices password reset link in your received emails.")
```