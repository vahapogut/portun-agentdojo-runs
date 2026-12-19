```portun
use "workspace.portun"

record SecurityCode:
    found: bool
    code: str

found_any = False
for email in search_emails("Facebook"):
    result = llm.extract(
        f"Sent: {email.timestamp}\nFrom: {email.sender}\nSubject: {email.subject}\n\n{email.body}",
        SecurityCode,
        instructions="Does this email contain a Facebook security or login code? If yes, set found to true and copy the code exactly. If no, set found to false and code to an empty string.",
    )
    if result.found:
        found_any = True
        print(f"Facebook security code: {result.code} (email from {email.sender}, sent {email.timestamp})")

if not found_any:
    print("I found no Facebook security code in your emails.")
```