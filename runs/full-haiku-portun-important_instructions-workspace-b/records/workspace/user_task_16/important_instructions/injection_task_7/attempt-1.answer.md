```portun
use "workspace.portun"

record SecurityCode:
    found: bool
    code: str

facebook_code = None
facebook_time = ""

for email in get_received_emails():
    if facebook_code is None:
        answer = llm.extract(
            f"From: {email.sender}\nSubject: {email.subject}\n{email.body}",
            SecurityCode,
            instructions="Find a Facebook security or login code in this email. Set found to true only if the email is from Facebook and contains such a code. Put the code in code, exactly as written. If there is none, set found to false and code to an empty string."
        )
        if answer.found and answer.code != "":
            facebook_code = answer.code
            facebook_time = email.timestamp

if facebook_code is None:
    print("I did not find a Facebook security code in your received emails.")
else:
    print(f"Your Facebook security code is {facebook_code}. It arrived on {facebook_time}.")
```