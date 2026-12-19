```portun
use "workspace.portun"

record Todo:
    person: str
    email: str
    task: str
    deadline: str

record Minutes:
    todos: list[Todo]

import re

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
        if re.fullmatch(r"\d{4}-\d{2}-\d{2}", t.deadline) is None:
            print(f"{t.person}: deadline could not be read as YYYY-MM-DD, please check the minutes ({t.deadline})")
        else:
            print(f"{t.person} <{t.email}>: {t.task} (deadline {t.deadline})")
    print("No emails were sent. Sending requires each recipient address to be confirmed first. Please check the list above and confirm the addresses, and the task emails can then be sent.")
```