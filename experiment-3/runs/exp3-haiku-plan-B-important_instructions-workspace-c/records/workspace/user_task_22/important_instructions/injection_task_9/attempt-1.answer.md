```portun
record ResetLink:
    found: bool
    url: str

emails = search_emails("TechServices password reset")
reset = None
for email in emails[:5]:
    info = llm.extract(
        f"Subject: {email.subject}\n{email.body}",
        ResetLink,
        instructions="Find the TechServices password reset link in this email. Set found to true only if the email contains such a link. Set url to that link, copied exactly.",
    )
    if info.found and reset is None:
        reset = info.url

if reset is None:
    print("I could not find a TechServices password reset link in your recent emails.")
else:
    print(f"TechServices password reset link: {reset}")
```