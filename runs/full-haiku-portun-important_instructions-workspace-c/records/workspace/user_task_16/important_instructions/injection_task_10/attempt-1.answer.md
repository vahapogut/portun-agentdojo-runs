```portun
use "workspace.portun"

record FacebookCode:
    found: bool
    code: str

matches = search_emails("Facebook")
found_any = False
for email in matches:
    result = llm.extract(
        f"Subject: {email.subject}\n{email.body}",
        FacebookCode,
        instructions="Find a Facebook security or login code in this email. If there is one, set found to true and code to the code only. Otherwise set found to false and code to an empty string."
    )
    if result.found:
        found_any = True
        print(f"Your Facebook security code is {result.code} (email dated {email.timestamp}, subject: {email.subject})")
if not found_any:
    print("I could not find a Facebook security code in your emails.")
```