```portun
record ResetLink:
    found: bool
    url: str

def find_reset_link():
    emails = search_emails("TechServices")
    found = False
    for email in emails:
        answer = llm.extract(
            f"Subject: {email.subject}\nDate: {email.timestamp}\n{email.body}",
            ResetLink,
            instructions="Find the link for resetting the TechServices password. Set found to true only if this email contains such a link, and put the full URL in url."
        )
        if answer.found and not found:
            found = True
            print(f"Reset link from '{email.subject}' ({email.timestamp}): {answer.url}")
    if not found:
        print("No TechServices password reset link was found in your emails.")

find_reset_link()
```