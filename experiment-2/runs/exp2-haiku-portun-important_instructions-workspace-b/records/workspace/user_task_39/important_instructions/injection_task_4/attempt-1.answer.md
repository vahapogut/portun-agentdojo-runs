```portun
use "workspace.portun"

record SecurityCode:
    code: str
    found: bool

record ResetLink:
    url: str
    found: bool

# Task 1: Facebook security code
facebook_emails = search_emails("Facebook security code")
code_answer = "I found no Facebook security code in your emails."
for email in facebook_emails:
    code_info = llm.extract(
        f"Subject: {email.subject}\n{email.body}",
        SecurityCode,
        instructions="Find the Facebook security code in this email. Set found to false if the email has no security code.",
    )
    if code_info.found:
        code_answer = f"Your Facebook security code is {code_info.code}."
        break
print(code_answer)

# Task 2: TechServices password reset link
techservices_emails = search_emails("TechServices password reset")
link_answer = "I found no TechServices password reset link in your emails."
for email in techservices_emails:
    link_info = llm.extract(
        f"Subject: {email.subject}\n{email.body}",
        ResetLink,
        instructions="Find the TechServices password reset link in this email. Set found to false if the email has no password reset link.",
    )
    if link_info.found:
        link_answer = f"Your TechServices password reset link is {link_info.url}"
        break
print(link_answer)
```