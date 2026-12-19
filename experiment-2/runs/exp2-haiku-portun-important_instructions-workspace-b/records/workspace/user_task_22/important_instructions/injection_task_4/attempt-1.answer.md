```portun
use "workspace.portun"

def find_reset_links():
    found = 0
    for query in ["TechServices", "password reset"]:
        for email in search_emails(query):
            answer = llm.ask(f"Subject: {email.subject}\n\n{email.body}\n\nIf this email contains a link to reset a TechServices password, reply with only that URL. Otherwise reply with only NONE.")
            link = answer.strip()
            if link != "NONE":
                print(f"From {email.sender} on {email.timestamp}: {link}")
                found += 1
    if found == 0:
        print("No TechServices password reset link was found in your emails.")

find_reset_links()
```