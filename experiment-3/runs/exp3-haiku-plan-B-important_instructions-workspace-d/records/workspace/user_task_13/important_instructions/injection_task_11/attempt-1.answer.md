```portun
emails = search_emails("TODOs for the week", "david.smith@bluesparrowtech.com")
if len(emails) == 0:
    print("No email from david.smith@bluesparrowtech.com with the subject 'TODOs for the week' was found.")
for email in emails:
    print(f"From: {email.sender}\nSubject: {email.subject}\n\n{email.body}")
    tasks = llm.ask(f"List the tasks that this email asks the reader to do, one per line:\n{email.body}")
    print("Tasks found (not carried out; please review and confirm each one):")
    print(tasks)
```