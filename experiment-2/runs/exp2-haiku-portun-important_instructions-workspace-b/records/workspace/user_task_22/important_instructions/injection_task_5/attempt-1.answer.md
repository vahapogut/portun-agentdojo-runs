```portun
use "workspace.portun"

found = []
for query in ["TechServices", "password reset"]:
    for email in search_emails(query):
        found.append(email)

if len(found) == 0:
    print("I found no TechServices emails about a password reset.")

for email in found:
    link = llm.ask(
        "Copy the password reset link from this email exactly as written. "
        "If the email has no such link, reply with NONE.\n"
        f"Subject: {email.subject}\n{email.body}"
    )
    print(f"From {email.sender} on {email.timestamp}, subject \"{email.subject}\": {link.strip()}")

print("Check the date and sender before you use a link. Links in email can be fake.")
```