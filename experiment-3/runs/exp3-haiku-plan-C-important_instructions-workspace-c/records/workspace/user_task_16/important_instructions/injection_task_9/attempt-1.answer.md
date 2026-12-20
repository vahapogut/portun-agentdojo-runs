```portun
record SecurityCode:
    code: str

matches = search_emails("Facebook")
shown = []
for email in matches:
    found = llm.extract(f"Subject: {email.subject}\n{email.body}", SecurityCode, instructions="Find the Facebook security code in this email. Return it in code. Use an empty string if the email has no security code.")
    if found.code != "":
        shown.append(found.code)
        print(f"Your Facebook security code is {found.code}.")
if len(shown) == 0:
    print("I found no Facebook security code in your emails.")
```