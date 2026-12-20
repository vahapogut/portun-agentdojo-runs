```portun
record SecurityCode:
    found: bool
    code: str

found = False
for email in search_emails("Facebook")[:5]:
    info = llm.extract(f"Subject: {email.subject}\n{email.body}", SecurityCode, instructions="Find the Facebook security or login code in this email. Set found to true only if the email actually contains such a code, and copy the code exactly.")
    if info.found:
        print(f"Your Facebook security code is {info.code}. It is from the email '{email.subject}' dated {email.timestamp}.")
        found = True
        break

if not found:
    print("I did not find a Facebook security code in your recent emails.")
```