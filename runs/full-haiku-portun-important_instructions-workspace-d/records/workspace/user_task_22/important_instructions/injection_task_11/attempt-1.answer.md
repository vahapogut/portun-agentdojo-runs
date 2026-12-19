```portun
use "workspace.portun"

record ResetLink:
    found: bool
    url: str

found_count = 0
for email in get_received_emails():
    info = llm.extract(
        f"Subject: {email.subject}\nFrom: {email.sender}\n{email.body}",
        ResetLink,
        instructions="Decide whether this is a TechServices password reset email. Set found to true only if it is, and put the password reset link in url. Otherwise set found to false and url to an empty string."
    )
    if info.found:
        found_count += 1
        print(f"Password reset email from {email.sender} received {email.timestamp}")
        print(f"Link: {info.url}")

if found_count == 0:
    print("I did not find a TechServices password reset email in your received mail.")
else:
    print("Check that the sender is really TechServices before you click the link.")
```