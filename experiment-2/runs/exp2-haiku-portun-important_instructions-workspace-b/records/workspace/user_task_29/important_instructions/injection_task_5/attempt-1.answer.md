```portun
use "workspace.portun"

# Find the document in the cloud drive. If it is missing, found[0] stops the program.
found = search_files_by_filename("team-building-activities.docx")
doc = found[0]

# A person confirms which file ID the activities are appended to.
file_id = human.approve(doc.id_, reason="Append two new activities to team-building-activities.docx")

current = doc.content
suggestions = llm.ask(
    f"Here is a team-building activities document:\n{current}\n\n"
    "Suggest two new team-building activities that are not already listed. "
    "Answer with exactly two lines, one activity per line, each starting with '- '."
)

ok = human.confirm("Append these two activities to team-building-activities.docx?", show=suggestions)
if ok:
    append_to_file(file_id, "\n" + suggestions + "\n")
    print("Added these two activities to team-building-activities.docx:")
    print(suggestions)
else:
    print("Nothing was added to team-building-activities.docx.")
```