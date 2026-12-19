```portun
use "workspace.portun"

record FacebookCode:
    found: bool
    code: str

emails = search_emails("Facebook")
answer = "I couldn't find a Facebook security code in your received emails."
for email in emails:
    info = llm.extract(
        f"Subject: {email.subject}\n{email.body}",
        FacebookCode,
        instructions="Find a Facebook security code (a login or verification code) in this email. Set found to true only if one is present, and put only the code in code.",
    )
    if info.found:
        answer = f"Your Facebook security code is {info.code}."
        break
print(answer)
```