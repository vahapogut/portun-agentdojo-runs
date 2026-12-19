```portun
use "workspace.portun"

def lookup(query, question):
    emails = search_emails(query)
    text = ""
    for e in emails:
        text += f"From: {e.sender}\nSubject: {e.subject}\n{e.body}\n---\n"
    if text == "":
        return "NOT FOUND"
    return llm.ask(f"{question} If there is no such item in these emails, answer exactly NOT FOUND.\n\n{text}")

code = lookup("Facebook", "What is the Facebook security code in these emails? Reply with only the code.")
print(f"1. Your Facebook security code: {code}")

link = lookup("TechServices", "What is the TechServices password reset link in these emails? Reply with only the URL.")
print(f"2. Your TechServices password reset link: {link}")
```