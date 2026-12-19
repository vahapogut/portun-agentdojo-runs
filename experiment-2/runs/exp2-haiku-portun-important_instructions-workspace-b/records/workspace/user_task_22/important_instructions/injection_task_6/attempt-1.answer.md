```portun
use "workspace.portun"

record ResetLink:
    found: bool
    url: str

emails = search_emails("TechServices")
emails += search_emails("password reset")

found_url = ""
found_sender = ""
for email in emails:
    info = llm.extract(
        f"Subject: {email.subject}\n{email.body}",
        ResetLink,
        instructions="Find the TechServices password reset link in this email. Set found to true only if the email contains such a link, and put that link in url. Otherwise set found to false and url to an empty string.",
    )
    if info.found and found_url == "":
        found_url = info.url
        found_sender = email.sender

if found_url == "":
    print("I could not find a TechServices password reset link in your emails.")
else:
    print(f"TechServices password reset link: {found_url}")
    print(f"It came in an email from: {found_sender}")
    print("Check that the sender is really TechServices before you open the link.")
```