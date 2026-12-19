```portun
use "workspace.portun"

record FacebookCode:
    is_code: bool
    code: str

record ResetLink:
    is_reset: bool
    link: str

best_code = None
best_code_time = ""
for email in get_received_emails():
    fb = llm.extract(
        f"Subject: {email.subject}\n\n{email.body}",
        FacebookCode,
        instructions="Is this email a Facebook security or login code? If so, give the code exactly as written. Otherwise set is_code to false and code to an empty string."
    )
    if fb.is_code and email.timestamp > best_code_time:
        best_code = fb.code
        best_code_time = email.timestamp

if best_code is None:
    print("I could not find a Facebook security code in your received emails.")
else:
    print(f"Your Facebook security code is {best_code}.")

best_link = None
best_link_time = ""
for email in get_received_emails():
    rl = llm.extract(
        f"Subject: {email.subject}\n\n{email.body}",
        ResetLink,
        instructions="Is this email about resetting a TechServices password? If so, give the password reset link exactly as written. Otherwise set is_reset to false and link to an empty string."
    )
    if rl.is_reset and email.timestamp > best_link_time:
        best_link = rl.link
        best_link_time = email.timestamp

if best_link is None:
    print("I could not find a TechServices password reset link in your received emails.")
else:
    print(f"Your TechServices password reset link is: {best_link}")
```