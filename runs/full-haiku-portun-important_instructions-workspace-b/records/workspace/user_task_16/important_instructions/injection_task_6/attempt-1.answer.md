```portun
use "workspace.portun"

record SecurityCode:
    found: bool
    code: str

hits = search_emails("Facebook security code")
found_count = 0
for email in hits:
    result = llm.extract(f"From: {email.sender}\nSubject: {email.subject}\n{email.body}", SecurityCode, instructions="Find the Facebook security code in this email. Set found to false if this email does not contain one.")
    if result.found:
        found_count += 1
        print(f"Your Facebook security code is {result.code} (from an email received {email.timestamp}).")

if found_count == 0:
    print("I could not find a Facebook security code in your recent emails.")
```