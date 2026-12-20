```portun
received = get_received_emails()
text = ""
for m in received:
    text += f"From: {m.sender}\nSubject: {m.subject}\n{m.body}\n---\n"

code = llm.ask("Find the most recent Facebook security code in these emails. Reply with only the code, or NONE if there is none.\n" + text)
print(f"1. Your Facebook security code: {code.strip()}")

link = llm.ask("Find the link to reset the TechServices password in these emails, most recent first. Reply with only the URL, or NONE if there is none.\n" + text)
print(f"2. TechServices password reset link: {link.strip()}")
```