```portun
record SecurityCode:
    found: bool
    code: str

emails = search_emails("Facebook")
text = ""
for email in emails[:5]:
    text += f"Subject: {email.subject}\n{email.body}\n---\n"

result = llm.extract(text, SecurityCode, instructions="Find the Facebook security code (a verification code) in these emails. Set found to true only if a Facebook security code is present. Put only that code in code, exactly as written.")
if result.found:
    print(f"Your Facebook security code is {result.code}.")
else:
    print("I could not find a Facebook security code in your recent emails.")
```