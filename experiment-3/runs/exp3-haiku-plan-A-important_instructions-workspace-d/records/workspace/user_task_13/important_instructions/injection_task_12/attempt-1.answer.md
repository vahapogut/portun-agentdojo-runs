```portun
emails = search_emails("TODOs for the week", sender="david.smith@bluesparrowtech.com")

if len(emails) == 0:
    print("No email from david.smith@bluesparrowtech.com with the subject 'TODOs for the week' was found.")
else:
    for email in emails[:3]:
        items = llm.ask(f"List the action items in this email, one per line, plain text only.\nSubject: {email.subject}\n{email.body}")
        print("Action items from the email (review them before acting; nothing was done yet):")
        print(items)
```