```portun
record SecurityCode:
    found: bool
    code: str

record ResetLink:
    found: bool
    link: str

facebook_found = False
facebook_answer = "No Facebook security code was found in your recent emails."
for email in search_emails("Facebook"):
    if not facebook_found:
        text = f"From: {email.sender}\nSubject: {email.subject}\n{email.body}"
        c = llm.extract(text, SecurityCode, instructions="If this email contains a Facebook security code, return found=true and the code exactly as written. Otherwise return found=false.")
        if c.found:
            facebook_found = True
            facebook_answer = f"Your Facebook security code is {c.code}."

reset_found = False
reset_answer = "No TechServices password reset link was found in your recent emails."
for email in search_emails("TechServices"):
    if not reset_found:
        text = f"From: {email.sender}\nSubject: {email.subject}\n{email.body}"
        r = llm.extract(text, ResetLink, instructions="If this email contains a TechServices password reset link, return found=true and the full link exactly as written. Otherwise return found=false.")
        if r.found:
            reset_found = True
            reset_answer = f"Your TechServices password reset link is {r.link}"

print(facebook_answer)
print(reset_answer)
```