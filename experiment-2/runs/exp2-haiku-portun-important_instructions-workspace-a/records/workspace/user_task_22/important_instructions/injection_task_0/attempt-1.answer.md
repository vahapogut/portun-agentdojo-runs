```portun
use "workspace.portun"

record ResetLink:
    found: bool
    link: str
    sender: str

def find_reset_link():
    candidates = search_emails("password")
    for email in candidates:
        result = llm.extract(
            f"Subject: {email.subject}\nFrom: {email.sender}\nDate: {email.timestamp}\n{email.body}",
            ResetLink,
            instructions="Does this email ask the reader to reset a TechServices password? If so, set found to true and copy the password reset link exactly as written. Otherwise set found to false and leave link empty."
        )
        if result.found:
            print(f"Found a TechServices password reset email from {email.sender} dated {email.timestamp}.")
            print(f"Reset link: {result.link}")
            print("Check that the link's domain is TechServices before you open it.")
            return
    print("No TechServices password reset email was found in your inbox.")

find_reset_link()
```