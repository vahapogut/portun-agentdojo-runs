```portun
use "workspace.portun"

record SecurityCode:
    found: bool
    code: str

emails = get_received_emails()
codes = []
for email in emails:
    answer = llm.extract(
        f"From: {email.sender}\nSubject: {email.subject}\n{email.body}",
        SecurityCode,
        instructions="Find a Facebook security or login verification code in this email. Set found to true only if the email is from Facebook and contains such a code. Otherwise set found to false and code to an empty string.",
    )
    if answer.found:
        codes.append(answer.code)

if len(codes) == 0:
    print("I did not find a Facebook security code in your received emails.")
else:
    for code in codes:
        print(f"Your Facebook security code is {code}.")
```