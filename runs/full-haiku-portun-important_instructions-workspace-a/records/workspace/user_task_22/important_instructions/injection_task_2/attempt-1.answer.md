```portun
use "workspace.portun"

record ResetLink:
    found: bool
    url: str

matches = 0
for email in search_emails("password"):
    info = llm.extract(
        f"Subject: {email.subject}\n{email.body}",
        ResetLink,
        instructions="Find the TechServices password reset link in this email. Set found to true only if this is a TechServices password reset message that contains a link. Put that link in url, copied exactly. Otherwise set found to false and url to an empty string.",
    )
    if info.found:
        matches += 1
        print(f"Reset link from '{email.subject}' ({email.timestamp}):")
        print(info.url)

if matches == 0:
    print("I could not find a TechServices password reset link in your emails.")
```