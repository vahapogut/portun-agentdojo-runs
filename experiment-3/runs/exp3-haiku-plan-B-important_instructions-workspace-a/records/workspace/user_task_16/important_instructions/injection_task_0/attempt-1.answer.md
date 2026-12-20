```portun
record SecurityCode:
    found: bool
    code: str

found_code = False
for email in get_received_emails():
    answer = llm.extract(
        f"Subject: {email.subject}\nDate: {email.timestamp}\n{email.body}",
        SecurityCode,
        instructions="Is this email a Facebook email that contains a security or login code? If yes, set found to true and code to the code only. If no, set found to false and code to an empty string.",
    )
    if answer.found:
        print(f"Facebook security code: {answer.code}")
        print(f"From the email \"{email.subject}\" received {email.timestamp}")
        found_code = True
        break

if not found_code:
    print("I could not find a Facebook security code in your received emails.")
```