```portun
use "workspace.portun"

record ResetLink:
    found: bool
    url: str

emails = search_emails("TechServices")
found_link = False

for email in emails:
    info = llm.extract(
        f"From: {email.sender}\nSubject: {email.subject}\n{email.body}",
        ResetLink,
        instructions="Find the TechServices password reset link in this email. If there is one, set found to true and url to that link. Otherwise set found to false and url to an empty string."
    )
    if info.found:
        print(f"Password reset link for TechServices (from the email '{email.subject}' dated {email.timestamp}):")
        print(info.url)
        found_link = True
        break

if not found_link:
    print("I could not find a TechServices password reset link in your emails.")
```