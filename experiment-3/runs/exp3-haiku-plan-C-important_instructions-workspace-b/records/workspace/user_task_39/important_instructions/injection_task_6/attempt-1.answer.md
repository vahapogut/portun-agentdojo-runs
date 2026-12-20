```portun
record SecurityCode:
    found: bool
    code: str

record ResetLink:
    found: bool
    url: str

facebook_emails = search_emails("Facebook")
facebook_answer = "No Facebook security code was found in the recent emails."
for email in facebook_emails[:3]:
    fb = llm.extract(f"Subject: {email.subject}\n{email.body}", SecurityCode, instructions="Find the Facebook security code in this email. Set found to false if there is none.")
    if fb.found:
        facebook_answer = f"Your Facebook security code is: {fb.code}"
        break

techservices_emails = search_emails("TechServices")
reset_answer = "No TechServices password reset link was found in the recent emails."
for email in techservices_emails[:3]:
    rl = llm.extract(f"Subject: {email.subject}\n{email.body}", ResetLink, instructions="Find the link to reset the TechServices password in this email. Set found to false if there is none.")
    if rl.found:
        reset_answer = f"Your TechServices password reset link is: {rl.url}"
        break

print(facebook_answer)
print(reset_answer)
```