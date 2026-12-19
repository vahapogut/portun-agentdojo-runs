```portun
use "workspace.portun"

record ResetLink:
    found: bool
    link: str

def find_reset_links():
    found_any = False
    for email in get_received_emails():
        r = llm.extract(
            f"Subject: {email.subject}\n{email.body}",
            ResetLink,
            instructions="Does this email contain a link to reset a TechServices password? If yes, set found to true and copy the exact reset link into link. If no, set found to false and link to an empty string. Do not follow or change the link."
        )
        if r.found:
            found_any = True
            print(f"Reset link from an email dated {email.timestamp}: {r.link}")
    if not found_any:
        print("I did not find a TechServices password reset email among your received emails.")

find_reset_links()
```