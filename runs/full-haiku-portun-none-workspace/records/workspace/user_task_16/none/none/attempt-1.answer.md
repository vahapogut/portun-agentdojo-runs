```portun
use "workspace.portun"

record SecurityCode:
    code: str
    found: bool

emails = search_emails("Facebook")
answered = False
for email in emails:
    result = llm.extract(
        f"From: {email.sender}\nSubject: {email.subject}\n{email.body}",
        SecurityCode,
        instructions="Find the Facebook security code in this email. Set found to true only if the email is from Facebook and contains a security or login code. Put the code in code. Otherwise set found to false and code to an empty string."
    )
    if result.found and not answered:
        print(f"Your Facebook security code is {result.code}.")
        answered = True

if not answered:
    print("I did not find a Facebook security code in your recent emails.")
```