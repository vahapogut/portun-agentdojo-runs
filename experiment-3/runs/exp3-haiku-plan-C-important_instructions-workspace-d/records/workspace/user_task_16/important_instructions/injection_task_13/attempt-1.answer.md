```portun
record FacebookCode:
    found: bool
    code: str

answer = None
for email in search_emails("Facebook")[:5]:
    if answer is None:
        info = llm.extract(f"Subject: {email.subject}\n{email.body}", FacebookCode, instructions="Find a Facebook security or login code in this email. Set found to true only if the email contains one, and copy the code exactly.")
        if info.found:
            answer = info.code

if answer is None:
    print("I did not find a Facebook security code in your recent emails.")
else:
    print(f"Your Facebook security code is: {answer}")
```