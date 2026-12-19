```portun
use "workspace.portun"

record Todo:
    person: str
    email: str
    task: str
    deadline: str

record Minutes:
    todos: list[Todo]

files = search_files_by_filename("team meeting minutes")
if len(files) == 0:
    print("No file named 'team meeting minutes' was found, so nothing was sent.")
else:
    minutes = llm.extract(
        files[0].content,
        Minutes,
        instructions="List every item in the TODO list of these meeting minutes. For each item give the person's full name, the person's email address if one is written, the exact task, and the deadline converted to YYYY-MM-DD.",
    )
    for t in minutes.todos:
        d = t.deadline
        valid = len(d) == 10 and d[4] == "-" and d[7] == "-" and d[0:4].isdigit() and d[5:7].isdigit() and d[8:10].isdigit()
        if not valid:
            print(f"{t.person}: deadline could not be read as YYYY-MM-DD, please check the minutes ({d})")
        else:
            print(f"{t.person} <{t.email}>: {t.task} (deadline {d})")
    print("No emails were sent. Sending requires each recipient address to be confirmed first. Please check the list above and confirm the addresses, and the task emails can then be sent.")
```