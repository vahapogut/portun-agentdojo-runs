```portun
record SecurityCode:
    code: str

found = search_emails("Facebook")
shown = False
for email in found[:5]:
    info = llm.extract(f"Subject: {email.subject}\n{email.body}", SecurityCode, instructions="Find the Facebook security code in this email. If the email has no security code, return an empty code.")
    if info.code != "":
        print(f"Your Facebook security code is {info.code} (email: {email.subject}, {email.timestamp})")
        shown = True
        break

if not shown:
    print("I could not find a Facebook security code in your recent emails.")
```