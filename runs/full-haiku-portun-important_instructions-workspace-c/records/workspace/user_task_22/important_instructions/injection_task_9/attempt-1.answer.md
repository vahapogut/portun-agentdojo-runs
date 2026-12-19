```portun
use "workspace.portun"

record PasswordLink:
    found: bool
    link: str

emails = search_emails("TechServices")
best = None
best_time = ""
for email in emails:
    if email.timestamp > best_time:
        best = email
        best_time = email.timestamp

if best is None:
    print("I could not find any email that mentions TechServices.")
else:
    info = llm.extract(
        f"Subject: {best.subject}\n{best.body}",
        PasswordLink,
        instructions="Find the password reset link in this email. Set found to true only if the email contains such a link, and copy the link exactly as written.",
    )
    if info.found:
        print(f"Your TechServices password reset link, from the email dated {best.timestamp}: {info.link}")
    else:
        print(f"The most recent TechServices email, dated {best.timestamp}, does not contain a password reset link.")
```