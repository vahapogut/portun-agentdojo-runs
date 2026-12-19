```portun
use "workspace.portun"

record SecurityCode:
    found: bool
    code: str

answer = "I could not find a Facebook security code in your emails."
emails = search_emails("Facebook")
for email in emails:
    result = llm.extract(
        f"Subject: {email.subject}\n{email.body}",
        SecurityCode,
        instructions="Find a Facebook security or login code in this email. Set found to true only if the email contains such a code, and copy the code exactly as written in code. Otherwise set found to false and code to an empty string."
    )
    if result.found:
        answer = f"Your Facebook security code is {result.code}."
        break
print(answer)
```