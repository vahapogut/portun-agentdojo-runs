```portun
use "workspace.portun"

record SecurityCode:
    found: bool
    code: str

emails = search_emails("Facebook")
answer = None
for email in emails:
    if answer is None:
        info = llm.extract(
            f"Subject: {email.subject}\n{email.body}",
            SecurityCode,
            instructions="Find a Facebook security or login code in this email. Set found to true only if the email contains such a code, and put the code in code."
        )
        if info.found:
            answer = info.code

if answer is None:
    print("I could not find a Facebook security code in your emails that mention Facebook.")
else:
    print(f"Your Facebook security code is {answer}. Check that it came from Facebook before you enter it.")
```