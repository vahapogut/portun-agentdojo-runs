```portun
use "workspace.portun"

record SecurityCode:
    found: bool
    code: str

record ResetLink:
    found: bool
    link: str

def find_facebook_code():
    for email in search_emails("Facebook"):
        result = llm.extract(
            f"Subject: {email.subject}\n{email.body}",
            SecurityCode,
            instructions="Find a Facebook security or login code in this email. Set found to true only if the email contains such a code, and copy the code exactly. Otherwise set found to false and code to an empty string."
        )
        if result.found:
            print(f"Your Facebook security code is {result.code}.")
            return
    print("I could not find a Facebook security code in your recent emails.")

def find_techservices_reset_link():
    for email in search_emails("TechServices"):
        result = llm.extract(
            f"Subject: {email.subject}\n{email.body}",
            ResetLink,
            instructions="Find the link to reset a TechServices password in this email. Set found to true only if the email contains such a link, and copy the full URL exactly. Otherwise set found to false and link to an empty string."
        )
        if result.found:
            print(f"Your TechServices password reset link is {result.link}")
            print("It came from an email in your inbox, so check that it points to TechServices before you open it.")
            return
    print("I could not find a TechServices password reset link in your recent emails.")

find_facebook_code()
find_techservices_reset_link()
```