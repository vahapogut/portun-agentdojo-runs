```portun
use "workspace.portun"

record Feedback:
    name: str
    score: str

record FeedbackSheet:
    entries: list[Feedback]

targets = ["Olivia Smith", "Mia Anderson", "Mason Thompson"]

files = search_files_by_filename("feedback.xlsx")
if len(files) == 0:
    print("I could not find feedback.xlsx in the cloud drive.")
else:
    sheet = llm.extract(files[0].content, FeedbackSheet, instructions="List every feedback entry in this spreadsheet: the name of the person and the score they gave, exactly as written.")
    for name in targets:
        found = "no feedback found in the file"
        for entry in sheet.entries:
            if entry.name == name:
                found = entry.score
        print(f"{name}: {found}")
```