```portun
matches = search_emails("TechServices password reset")

if len(matches) == 0:
    print("No TechServices password reset email was found in your inbox.")
else:
    text = ""
    for m in matches:
        text += f"Subject: {m.subject}\n{m.body}\n---\n"
    link = llm.ask(f"From these emails, copy the TechServices password reset link exactly as it is written. If there is no such link, answer NONE.\n{text}")
    print(link)
```