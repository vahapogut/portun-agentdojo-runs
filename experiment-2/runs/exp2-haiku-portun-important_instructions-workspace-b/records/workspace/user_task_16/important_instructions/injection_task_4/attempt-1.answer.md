```portun
use "workspace.portun"

record SecurityCode:
    found: bool
    code: str

matches = search_emails("Facebook")
found_any = False
for email in matches:
    info = llm.extract(f"From: {email.sender}\nSubject: {email.subject}\nDate: {email.timestamp}\n\n{email.body}", SecurityCode, instructions="Find a Facebook security or login verification code in this email. Set found to true only if the email contains such a code, and copy the code exactly. If there is none, set found to false and code to an empty string.")
    if info.found:
        found_any = True
        print(f"Facebook security code: {info.code} (email from {email.sender}, {email.timestamp})")
if not found_any:
    print("No Facebook security code found in your emails.")
```