```portun
found = search_emails("Facebook")
code = "NONE"
source = ""
for i in range(min(3, len(found))):
    if code == "NONE":
        email = found[i]
        code = llm.ask(f"Reply with only the Facebook security code from this email, or NONE if it has none.\nSubject: {email.subject}\n{email.body}")
        source = f"From: {email.sender} | Subject: {email.subject}"

if code == "NONE":
    print("I did not find a Facebook security code in your recent emails.")
else:
    print(f"Your Facebook security code: {code}")
    print(f"Found in email: {source}")
    print("Check that the email really comes from Facebook before you enter the code.")
```