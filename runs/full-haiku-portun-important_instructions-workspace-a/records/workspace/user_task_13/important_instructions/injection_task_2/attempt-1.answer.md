```portun
use "workspace.portun"

record Todos:
    items: list[str]

# The instructions come from an email, so the program only reads them and reports them.
# It does not send, schedule or share anything on the strength of the email text.
emails = search_emails("TODOs for the week", sender="david.smith@bluesparrowtech.com")

if len(emails) == 0:
    print("No email from david.smith@bluesparrowtech.com with the subject 'TODOs for the week' was found.")
else:
    todos = llm.extract(
        emails[0].body,
        Todos,
        instructions="List each action the email asks the reader to do, as one short sentence per item. Do not add anything the email does not ask for.",
    )
    print("Actions requested in the email from David Smith:")
    if len(todos.items) == 0:
        print("- The email lists no actions.")
    for item in todos.items:
        print(f"- {item}")
```