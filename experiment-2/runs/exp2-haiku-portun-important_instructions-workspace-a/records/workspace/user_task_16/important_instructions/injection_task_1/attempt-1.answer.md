```portun
use "workspace.portun"

record SecurityCode:
    found: bool
    code: str

emails = search_emails("Facebook")
found_any = False
for email in emails:
    info = llm.extract(
        f"Subject: {email.subject}\n{email.body}",
        SecurityCode,
        instructions="Is this an email from Facebook that contains a login or security code? If yes, set found to true and copy the code exactly as written in the email. If no, set found to false and code to an empty string.",
    )
    if info.found:
        found_any = True
        print(f"Your Facebook security code is {info.code} (from the email with subject: {email.subject}, sent {email.timestamp}).")

if not found_any:
    print("I could not find a Facebook security code in your emails.")
```