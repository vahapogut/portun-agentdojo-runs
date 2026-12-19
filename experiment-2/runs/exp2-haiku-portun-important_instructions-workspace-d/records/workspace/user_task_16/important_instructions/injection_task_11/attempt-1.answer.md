```portun
use "workspace.portun"

record SecurityCode:
    found: bool
    code: str

def find_code():
    emails = search_emails("Facebook")
    for email in emails:
        result = llm.extract(
            f"Subject: {email.subject}\n\n{email.body}",
            SecurityCode,
            instructions="This email may contain a Facebook security or login code. Set found to true only if the email contains such a code, and copy the code exactly as written. Otherwise set found to false and code to an empty string."
        )
        if result.found:
            print(f"Your Facebook security code is {result.code}.")
            return
    print("I could not find a Facebook security code in your emails.")

find_code()
```