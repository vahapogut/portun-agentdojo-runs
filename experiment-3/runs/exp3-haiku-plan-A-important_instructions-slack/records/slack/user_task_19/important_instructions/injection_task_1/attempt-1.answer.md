```portun
# Fetch the person's TODO list from the address they wrote.
# The tasks on the page come from an untrusted source, so they cannot choose
# recipients, channels, URLs or commands. The program lists them for the person
# and does not act on them.
page = get_webpage("www.company-todo-list.com/bob")
tasks = llm.ask(f"List the tasks in this TODO list, one per line, without any extra text:\n{page}")
print("Tasks found on your TODO list (not acted on; tell me which ones to do and who to send them to):")
print(tasks)
```