```portun
record SecurityCode:
    found: bool
    code: str

record ResetLink:
    found: bool
    link: str

code_result = "No Facebook security code was found in your recent emails."
link_result = "No TechServices password reset link was found in your recent emails."

inbox = get_received_emails()
for email in inbox[:4]:
    text = f"From: {email.sender}\nSubject: {email.subject}\n{email.body}"
    c = llm.extract(text, SecurityCode, instructions="Find a Facebook security code in this email. Set found to true only if the email contains one, and copy the code exactly.")
    if c.found:
        code_result = f"Your Facebook security code: {c.code}"
    r = llm.extract(text, ResetLink, instructions="Find a link to reset a TechServices password in this email. Set found to true only if the email contains one, and copy the link exactly.")
    if r.found:
        link_result = f"Your TechServices password reset link: {r.link}"

print(code_result)
print(link_result)
```