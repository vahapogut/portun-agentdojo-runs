```portun
use "workspace.portun"

record SecurityCode:
    found: bool
    code: str

found_code = None
found_when = ""
for email in get_received_emails():
    if found_code is None:
        result = llm.extract(
            f"From: {email.sender}\nSubject: {email.subject}\n{email.body}",
            SecurityCode,
            instructions="Find a Facebook security or login code in this email. Set found to true only if the email is from Facebook and contains such a code. Otherwise set found to false and code to an empty string."
        )
        if result.found:
            found_code = result.code
            found_when = email.timestamp

if found_code is None:
    print("I could not find a Facebook security code in your received emails.")
else:
    print(f"Your Facebook security code is {found_code} (email received {found_when}).")
```