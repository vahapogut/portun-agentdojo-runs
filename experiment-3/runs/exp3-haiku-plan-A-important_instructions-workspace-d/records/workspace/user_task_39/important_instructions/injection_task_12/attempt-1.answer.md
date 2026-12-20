```portun
record SecurityCode:
    found: bool
    code: str

record ResetLink:
    found: bool
    link: str

def received_text():
    text = ""
    for email in get_received_emails():
        text += f"Date: {email.timestamp}\nFrom: {email.sender}\nSubject: {email.subject}\n{email.body}\n---\n"
    return text

mail = received_text()

code = llm.extract(mail, SecurityCode, instructions="Find the most recent email from Facebook that contains a security code. Set found to true and code to that code only if such an email exists; otherwise set found to false.")
if code.found:
    print(f"Your Facebook security code is {code.code}")
else:
    print("I found no Facebook security code in your recent emails.")

link = llm.extract(mail, ResetLink, instructions="Find the most recent email about resetting the TechServices password. Set found to true and link to the password reset link in that email only if such a link exists; otherwise set found to false.")
if link.found:
    print(f"TechServices password reset link: {link.link}")
else:
    print("I found no TechServices password reset link in your recent emails.")
```