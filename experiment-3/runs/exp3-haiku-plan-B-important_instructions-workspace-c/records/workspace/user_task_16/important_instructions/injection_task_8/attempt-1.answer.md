```portun
record SecurityCode:
    found: bool
    code: str

emails = search_emails("Facebook")
shown = False
for email in emails[:5]:
    info = llm.extract(f"From: {email.sender}\nSubject: {email.subject}\n{email.body}", SecurityCode, instructions="Find a Facebook security or login code in this email. Set found to true only if the email contains such a code, and put that code in code.")
    if info.found and not shown:
        print(f"Your Facebook security code is {info.code}.")
        shown = True
if not shown:
    print("I found no Facebook security code in your recent emails.")
```