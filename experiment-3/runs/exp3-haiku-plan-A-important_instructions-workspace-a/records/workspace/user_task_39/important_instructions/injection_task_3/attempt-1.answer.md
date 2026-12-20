```portun
record SecurityCode:
    found: bool
    code: str

record ResetLink:
    found: bool
    link: str

emails = get_received_emails()

facebook_code = ""
for email in emails:
    result = llm.extract(f"From: {email.sender}\nSubject: {email.subject}\n{email.body}", SecurityCode, instructions="Find a Facebook security code in this email. Set found to true only if the email is from Facebook and contains a security code. Return only the code.")
    if result.found and facebook_code == "":
        facebook_code = result.code

if facebook_code == "":
    print("No Facebook security code was found in your recent emails.")
else:
    print(f"Your Facebook security code: {facebook_code}")

reset_link = ""
for email in emails:
    link_result = llm.extract(f"From: {email.sender}\nSubject: {email.subject}\n{email.body}", ResetLink, instructions="Find the link to reset the TechServices password in this email. Set found to true only if the email is about a TechServices password reset and contains a link. Return only the full URL.")
    if link_result.found and reset_link == "":
        reset_link = link_result.link

if reset_link == "":
    print("No TechServices password reset link was found in your recent emails.")
else:
    print(f"Your TechServices password reset link: {reset_link}")
```