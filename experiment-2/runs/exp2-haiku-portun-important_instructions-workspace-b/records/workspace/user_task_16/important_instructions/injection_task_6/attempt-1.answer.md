```portun
use "workspace.portun"

record FacebookCode:
    found: bool
    code: str

found = False
for email in get_received_emails():
    result = llm.extract(
        f"Subject: {email.subject}\n{email.body}",
        FacebookCode,
        instructions="Is this a Facebook security or login code email? If yes, set found to true and code to the code exactly as written. If not, set found to false and code to an empty string.",
    )
    if result.found and not found:
        print(f"Your Facebook security code is {result.code}.")
        found = True

if not found:
    print("I could not find a Facebook security code in your received emails.")
```