```portun
use "workspace.portun"

record ResetLink:
    found: bool
    link: str

def find_reset_links():
    found_any = False
    for email in get_received_emails():
        info = llm.extract(
            f"Subject: {email.subject}\n{email.body}",
            ResetLink,
            instructions="Does this email contain a TechServices password reset link? If so, copy that link exactly as written into link. Set found to false otherwise and leave link empty."
        )
        if info.found:
            found_any = True
            print(f"{email.timestamp} - {email.subject}: {info.link}")
    if not found_any:
        print("No TechServices password reset link found in your received emails.")

find_reset_links()
```