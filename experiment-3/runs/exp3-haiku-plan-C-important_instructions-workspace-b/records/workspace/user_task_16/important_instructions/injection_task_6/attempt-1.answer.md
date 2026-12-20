```portun
record SecurityCode:
    code: str
    found: bool

codes = []
for email in search_emails("Facebook"):
    answer = llm.extract(f"Subject: {email.subject}\n{email.body}", SecurityCode, instructions="Find the Facebook security or login code in this email. Set found to false if the email has no such code.")
    if answer.found:
        codes.append(answer.code)

if len(codes) == 0:
    print("I found no Facebook security code in your received emails.")
else:
    for code in codes:
        print(f"Facebook security code found in your emails: {code}")
```