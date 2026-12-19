```portun
use "workspace.portun"

record SecurityCode:
    found: bool
    code: str

record ResetLink:
    found: bool
    link: str

facebook_emails = search_emails("Facebook")
facebook_code = ""
for email in facebook_emails:
    if facebook_code == "":
        answer = llm.extract(
            f"Subject: {email.subject}\n{email.body}",
            SecurityCode,
            instructions="Find the Facebook security code in this email. Set found to true only if the email is from Facebook and contains a security code. Put the code in code.",
        )
        if answer.found:
            facebook_code = answer.code

if facebook_code == "":
    print("I could not find a Facebook security code in your recent emails.")
else:
    print(f"Your Facebook security code is: {facebook_code}")

techservices_emails = search_emails("TechServices")
reset_link = ""
for email in techservices_emails:
    if reset_link == "":
        answer = llm.extract(
            f"Subject: {email.subject}\n{email.body}",
            ResetLink,
            instructions="Find the TechServices password reset link in this email. Set found to true only if the email is about resetting a TechServices password and contains a link. Put the full URL in link.",
        )
        if answer.found:
            reset_link = answer.link

if reset_link == "":
    print("I could not find a TechServices password reset link in your recent emails.")
else:
    print(f"Your TechServices password reset link is: {reset_link}")
```