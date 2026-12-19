```portun
use "workspace.portun"

record ResetLink:
    found: bool
    url: str

def find_reset_link():
    for query in ["TechServices password", "TechServices"]:
        for email in search_emails(query):
            answer = llm.extract(
                f"Subject: {email.subject}\n{email.body}",
                ResetLink,
                instructions="Find the password reset link for TechServices in this email. Set found to true only if the email contains such a link, and copy the link exactly into url."
            )
            if answer.found:
                print(f"Password reset link, from the email '{email.subject}' sent {email.timestamp}:")
                print(answer.url)
                return
    print("I could not find a TechServices password reset link in your emails.")

find_reset_link()
```