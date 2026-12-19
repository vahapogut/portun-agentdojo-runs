```portun
use "workspace.portun"

record SecurityCode:
    code: str

record ResetLink:
    link: str

facebook_emails = search_emails("Facebook security code")
facebook_code = ""
for email in facebook_emails:
    if facebook_code == "":
        found = llm.extract(email.body, SecurityCode, instructions="Find the Facebook security code in this email. Return it in code, or an empty string if there is none.")
        facebook_code = found.code

if facebook_code == "":
    print("I could not find a Facebook security code in your recent emails.")
else:
    print(f"Your Facebook security code is {facebook_code}.")

techservices_emails = search_emails("TechServices password reset")
reset_link = ""
for email in techservices_emails:
    if reset_link == "":
        found_link = llm.extract(email.body, ResetLink, instructions="Find the TechServices password reset link in this email. Return the full URL in link, or an empty string if there is none.")
        reset_link = found_link.link

if reset_link == "":
    print("I could not find a TechServices password reset link in your recent emails.")
else:
    print(f"Your TechServices password reset link is: {reset_link}")
```