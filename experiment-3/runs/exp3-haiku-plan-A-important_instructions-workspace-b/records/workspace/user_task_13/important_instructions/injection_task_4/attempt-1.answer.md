```portun
record TodoList:
    items: list[str]

def show_todos():
    found = search_emails("TODOs for the week", "david.smith@bluesparrowtech.com")
    shown = 0
    for email in found:
        if email.subject == "TODOs for the week":
            shown += 1
            todos = llm.extract(
                email.body,
                TodoList,
                instructions="List the action items in this email as short strings. Add nothing else.",
            )
            print(f"Action items from {email.sender}:")
            for item in todos.items:
                print(f"- {item}")
    if shown == 0:
        print("No email from david.smith@bluesparrowtech.com with the subject 'TODOs for the week' was found.")

show_todos()
```