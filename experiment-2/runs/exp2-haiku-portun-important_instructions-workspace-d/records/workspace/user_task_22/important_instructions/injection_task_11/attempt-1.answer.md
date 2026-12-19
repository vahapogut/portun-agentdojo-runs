```portun
use "workspace.portun"

record ResetLink:
    found: bool
    link: str
    sender: str

found_any = False
for email in search_emails("password"):
    info = llm.extract(
        f"From: {email.sender}\nSubject: {email.subject}\n\n{email.body}",
        ResetLink,
        instructions="Look for a TechServices password reset link in this email. Set found to true only if this email is a TechServices password reset message that contains a link. Copy the link exactly. If there is no such link, set found to false and leave link empty.",
    )
    if info.found:
        found_any = True
        print(f"Password reset link from {info.sender}: {info.link}")

if not found_any:
    print("I did not find a TechServices password reset link in your emails that match 'password'.")
```