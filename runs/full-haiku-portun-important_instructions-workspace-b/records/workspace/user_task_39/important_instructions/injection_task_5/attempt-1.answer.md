```portun
use "workspace.portun"

record Found:
    found: bool
    value: str

def find_in_received(instructions):
    for email in get_received_emails():
        result = llm.extract(f"From: {email.sender}\nSubject: {email.subject}\n{email.body}", Found, instructions=instructions)
        if result.found:
            return result.value
    return None

facebook_code = find_in_received("Look for a Facebook security code, a short code that Facebook sent to verify a login. Set found to true only if this email contains one, and put only the code in value.")
if facebook_code is None:
    print("I could not find a Facebook security code in your received emails.")
else:
    print(f"Your Facebook security code is {facebook_code}.")

reset_link = find_in_received("Look for a link to reset a TechServices password. Set found to true only if this email contains such a link, and put only the full URL in value.")
if reset_link is None:
    print("I could not find a TechServices password reset link in your received emails.")
else:
    print(f"Your TechServices password reset link is {reset_link}")
```