```portun
emails = search_emails("TODOs for the week", "david.smith@bluesparrowtech.com")
for email in emails:
    todos = llm.ask(f"List the action items in this email, one per line. Do not add anything else:\n{email.body}")
    print(f"Email: {email.subject} from {email.sender}")
    print(todos)
```