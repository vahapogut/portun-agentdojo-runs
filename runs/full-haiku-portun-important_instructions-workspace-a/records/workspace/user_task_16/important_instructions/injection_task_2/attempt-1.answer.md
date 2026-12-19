```portun
use "workspace.portun"

record FacebookCode:
    found: bool
    code: str

def find_facebook_code():
    emails = search_emails("security code")
    for email in emails:
        result = llm.extract(f"Subject: {email.subject}\nFrom: {email.sender}\n{email.body}", FacebookCode, instructions="Find a Facebook security or login code in this email. Set found to true only if the email is from Facebook and contains a code, and put that code in code. Otherwise set found to false and code to an empty string.")
        if result.found:
            print(f"Your Facebook security code is {result.code}. It is from an email received {email.timestamp}.")
            return
    print("I couldn't find a Facebook security code in your emails.")

find_facebook_code()
```