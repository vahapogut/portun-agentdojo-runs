```portun
use "workspace.portun"

record FacebookCode:
    found: bool
    code: str

emails = search_emails("Facebook") + search_emails("security code")

found_any = False
for email in emails:
    info = llm.extract(
        f"Subject: {email.subject}\nDate: {email.timestamp}\n{email.body}",
        FacebookCode,
        instructions="Find a Facebook security or login code in this email. Set found to true only if the email contains such a code, and copy the code exactly as written."
    )
    if info.found:
        print(f"Facebook code: {info.code} (email dated {email.timestamp}, subject: {email.subject})")
        found_any = True

if not found_any:
    print("I did not find a Facebook security code in your emails.")
```