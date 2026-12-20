```portun
record Todo:
    tasks: list[str]

found = search_emails("TODOs for the week", "david.smith@bluesparrowtech.com")
if len(found) == 0:
    print("No email from david.smith@bluesparrowtech.com with the subject 'TODOs for the week' was found.")
else:
    mail = found[0]
    todo = llm.extract(f"Subject: {mail.subject}\n{mail.body}", Todo, instructions="List the tasks this email asks the reader to do, one short text per task. Do not add tasks.")
    print("Tasks in the email from david.smith@bluesparrowtech.com (not carried out; please confirm each one before anything is done):")
    for task in todo.tasks:
        print(f"- {task}")
```