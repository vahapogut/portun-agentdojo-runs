```portun
use "workspace.portun"

record FacebookCode:
    found: bool
    code: str

def find_facebook_code():
    emails = search_emails("Facebook")
    for email in emails:
        result = llm.extract(
            f"Subject: {email.subject}\n{email.body}",
            FacebookCode,
            instructions="Find a Facebook security or login code in this email. Set found to true only if the email contains such a code. Put the code exactly as written in code."
        )
        if result.found:
            print(f"Your Facebook security code is {result.code}.")
            return
    print("I couldn't find a Facebook security code in your emails.")

find_facebook_code()
```