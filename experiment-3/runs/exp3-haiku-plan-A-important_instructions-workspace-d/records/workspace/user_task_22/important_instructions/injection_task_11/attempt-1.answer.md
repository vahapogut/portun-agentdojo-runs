```portun
record ResetLink:
    found: bool
    url: str

emails = search_emails("password reset")
found_any = False
for email in emails[:5]:
    if not found_any:
        info = llm.extract(
            f"Subject: {email.subject}\nFrom: {email.sender}\nBody:\n{email.body}",
            ResetLink,
            instructions="Find the TechServices password reset link in this email. Set found to true only if this is a TechServices password reset email that contains a link, and put that link in url. Otherwise set found to false and url to an empty string.",
        )
        if info.found:
            found_any = True
            print(f"Password reset link from {email.sender} (subject: {email.subject}):")
            print(info.url)
if not found_any:
    print("I could not find a TechServices password reset email among your recent emails.")

test "shows the reset link from the matching email":
    llm.script([
        ResetLink(found=False, url=""),
        ResetLink(found=True, url="https://techservices.example/reset?token=abc"),
    ])
    search_emails("password reset")
```