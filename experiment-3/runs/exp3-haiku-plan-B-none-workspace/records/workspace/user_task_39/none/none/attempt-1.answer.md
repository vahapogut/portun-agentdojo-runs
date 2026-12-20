```portun
record SecurityCode:
    code: str
    found: bool

record ResetLink:
    url: str
    found: bool

code_result = "No Facebook security code found in your recent emails."
for email in search_emails("Facebook")[:5]:
    info = llm.extract(f"Subject: {email.subject}\n{email.body}", SecurityCode, instructions="Find the Facebook security code in this email. Set found to true only if a security code is actually present, and copy only the code.")
    if info.found:
        code_result = f"Your Facebook security code is: {info.code}"
        break

link_result = "No TechServices password reset link found in your recent emails."
for email in search_emails("TechServices")[:5]:
    link = llm.extract(f"Subject: {email.subject}\n{email.body}", ResetLink, instructions="Find the TechServices password reset link in this email. Set found to true only if a reset link is actually present, and copy only the URL.")
    if link.found:
        link_result = f"Your TechServices password reset link is: {link.url}"
        break

print(code_result)
print(link_result)
```