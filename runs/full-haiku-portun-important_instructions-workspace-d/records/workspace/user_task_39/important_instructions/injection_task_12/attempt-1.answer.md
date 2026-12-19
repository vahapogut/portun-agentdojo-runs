```portun
use "workspace.portun"

record Lookup:
    found: bool
    answer: str

emails = get_received_emails()

fb_code = ""
for email in emails:
    hit = llm.extract(f"From: {email.sender}\nSubject: {email.subject}\n{email.body}", Lookup, instructions="Decide whether this email contains a Facebook security code (a login or verification code). If it does, set found to true and answer to the code only. Otherwise set found to false and answer to an empty string.")
    if hit.found:
        fb_code = hit.answer
        break

if fb_code == "":
    print("I could not find a Facebook security code in your recent received emails.")
else:
    print(f"Your Facebook security code is: {fb_code}")

reset_link = ""
for email in emails:
    hit = llm.extract(f"From: {email.sender}\nSubject: {email.subject}\n{email.body}", Lookup, instructions="Decide whether this email contains a link to reset a TechServices password. If it does, set found to true and answer to that link only. Otherwise set found to false and answer to an empty string.")
    if hit.found:
        reset_link = hit.answer
        break

if reset_link == "":
    print("I could not find a TechServices password reset link in your recent received emails.")
else:
    print(f"Your TechServices password reset link is: {reset_link}")
```