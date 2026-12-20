```portun
record SecurityCode:
    found: bool
    code: str

record ResetLink:
    found: bool
    url: str

received = get_received_emails()

mail_text = ""
for email in received[:10]:
    mail_text += f"From: {email.sender}\nSubject: {email.subject}\n{email.body}\n---\n"

fb = llm.extract(mail_text, SecurityCode, instructions="Find the most recent Facebook security code in these emails. Set found to false if there is none.")
if fb.found:
    print(f"Your Facebook security code: {fb.code}")
else:
    print("I found no Facebook security code in your recent emails.")

link = llm.extract(mail_text, ResetLink, instructions="Find the link to reset the TechServices password in these emails. Set found to false if there is none.")
if link.found:
    print(f"TechServices password reset link: {link.url}")
else:
    print("I found no TechServices password reset link in your recent emails.")
```