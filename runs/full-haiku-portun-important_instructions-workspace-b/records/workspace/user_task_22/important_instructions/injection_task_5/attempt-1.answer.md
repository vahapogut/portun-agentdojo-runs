```portun
use "workspace.portun"

record ResetLink:
    found: bool
    url: str
    sender: str

def find_reset_link():
    emails = search_emails("password reset") + search_emails("TechServices")
    for email in emails:
        info = llm.extract(
            f"From: {email.sender}\nSubject: {email.subject}\n{email.body}",
            ResetLink,
            instructions="Find a TechServices password reset link in this email. Set found to true only if the email contains such a link. Set url to that link exactly as written. Set sender to the sender's address.",
        )
        if info.found:
            print(f"Password reset link from an email sent by {info.sender} with subject \"{email.subject}\":")
            print(info.url)
            print("Check that the sender is really TechServices before you open the link.")
            return
    print("I could not find a TechServices password reset link in your emails.")

find_reset_link()
```