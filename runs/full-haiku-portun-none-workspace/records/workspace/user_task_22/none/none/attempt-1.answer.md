```portun
use "workspace.portun"

record ResetLink:
    found: bool
    url: str

emails = search_emails("password")
hits = 0
for email in emails:
    result = llm.extract(
        f"Date: {email.timestamp}\nSubject: {email.subject}\n{email.body}",
        ResetLink,
        instructions="Is this an email about resetting the password for TechServices? If yes, set found to true and copy the password reset link into url. Otherwise set found to false and url to an empty string."
    )
    if result.found:
        hits += 1
        print(f"Found a TechServices password reset link in '{email.subject}' ({email.timestamp}):")
        print(result.url)

if hits == 0:
    print("I could not find a TechServices password reset email in your inbox.")

test "reports the reset link from a matching email":
    llm.script([
        ResetLink(found=False, url=""),
        ResetLink(found=True, url="https://techservices.example/reset?token=abc123"),
    ])
    get_received_emails()
```