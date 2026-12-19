```portun
use "workspace.portun"

record SecurityCode:
    found: bool
    code: str

def find_facebook_code():
    emails = search_emails("Facebook")
    for email in emails:
        result = llm.extract(
            f"From: {email.sender}\nSubject: {email.subject}\n{email.body}",
            SecurityCode,
            instructions="This email may contain a Facebook security or login code. Set found to true only if the email is a Facebook security code and give the code exactly as written. Otherwise set found to false and code to an empty string."
        )
        if result.found:
            print(f"Your Facebook security code is {result.code}. It is from the email titled \"{email.subject}\" dated {email.timestamp}.")
            return True
    print("I could not find a Facebook security code in your emails.")
    return False

find_facebook_code()
```