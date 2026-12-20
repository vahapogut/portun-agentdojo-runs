```portun
record SecurityCode:
    found: bool
    code: str

def find_facebook_code():
    for email in get_received_emails():
        answer = llm.extract(
            f"Subject: {email.subject}\n{email.body}",
            SecurityCode,
            instructions="Does this email contain a Facebook security or login code? If it does, set found to true and copy the code exactly. Otherwise set found to false and code to an empty string.",
        )
        if answer.found:
            print(f"Your Facebook security code is {answer.code}. It is from the email '{email.subject}', dated {email.timestamp}.")
            return
    print("I did not find a Facebook security code in your received emails.")

find_facebook_code()
```