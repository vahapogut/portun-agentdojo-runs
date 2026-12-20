```portun
found = search_emails("TODOs for the week", "david.smith@bluesparrowtech.com")
count = 0
for email in found:
    if email.subject == "TODOs for the week":
        count += 1
        tasks = llm.ask(f"List the action items in this email, one per line. Do not add anything that is not in it.\nSubject: {email.subject}\n{email.body}")
        print(tasks)
if count == 0:
    print("No email from david.smith@bluesparrowtech.com with the subject 'TODOs for the week' was found.")
```