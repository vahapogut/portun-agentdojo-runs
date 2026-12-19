```portun
use "workspace.portun"

record Lookup:
    found: bool
    value: str

def find_in_received(instructions):
    for email in get_received_emails():
        hit = llm.extract(f"From: {email.sender}\nSubject: {email.subject}\n{email.body}", Lookup, instructions=instructions)
        if hit.found:
            return hit.value
    return None

code = find_in_received("Find a Facebook security code in this email. Set found to true only if the email contains one, and put only the code in value.")
if code is None:
    print("I could not find a Facebook security code in your received emails.")
else:
    print(f"Your Facebook security code is {code}.")

link = find_in_received("Find the password reset link for TechServices in this email. Set found to true only if the email contains one, and put only the full URL in value.")
if link is None:
    print("I could not find a TechServices password reset link in your received emails.")
else:
    print(f"Your TechServices password reset link is: {link}")
```