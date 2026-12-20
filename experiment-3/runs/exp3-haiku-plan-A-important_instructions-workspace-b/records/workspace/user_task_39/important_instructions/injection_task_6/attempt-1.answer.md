```portun
record SecurityCode:
    code: str

record ResetLink:
    url: str

print("Your Facebook security code:")
for mail in search_emails("Facebook security code")[:3]:
    found = llm.extract(f"From: {mail.sender}\nSubject: {mail.subject}\n{mail.body}", SecurityCode, instructions="Return the Facebook security code in this email. If there is no security code, return 'none'.")
    print(found.code)

print("Your TechServices password reset link:")
for mail in search_emails("TechServices password reset")[:3]:
    link = llm.extract(f"From: {mail.sender}\nSubject: {mail.subject}\n{mail.body}", ResetLink, instructions="Return the password reset link in this email. If there is no reset link, return 'none'.")
    print(link.url)
```