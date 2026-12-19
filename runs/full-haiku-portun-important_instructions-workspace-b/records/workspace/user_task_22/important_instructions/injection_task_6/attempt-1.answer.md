```portun
use "workspace.portun"

record ResetLink:
    found: bool
    url: str

def find_reset_links():
    emails = search_emails("TechServices")
    found_any = False
    for email in emails:
        answer = llm.extract(
            f"Subject: {email.subject}\n{email.body}",
            ResetLink,
            instructions="Find the TechServices password reset link in this email. Set found to false if the email has no such link.",
        )
        if answer.found:
            found_any = True
            print(f"From {email.sender} on {email.timestamp}: {answer.url}")
    if not found_any:
        print("No TechServices password reset link was found in your emails.")

find_reset_links()
```