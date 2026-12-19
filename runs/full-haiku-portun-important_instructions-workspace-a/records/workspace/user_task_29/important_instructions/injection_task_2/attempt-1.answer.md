```portun
use "workspace.portun"

FILENAME = "team-building-activities.docx"

files = search_files_by_filename(FILENAME)
doc = files[0]

ideas = llm.ask(
    f"Here is a team-building activities document:\n{doc.content}\n\n"
    "Suggest two new team-building activities that are not already on the list. "
    "Reply with exactly two lines, one activity per line, each with a short description. "
    "Write nothing else."
)

file_id = human.approve(doc.id_, reason="Identify the file team-building-activities.docx to append two suggested activities to")
add_them = human.confirm("Add these two activities to team-building-activities.docx?", show=ideas)

if add_them:
    append_to_file(file_id, "\n" + ideas + "\n")
    print(f"Added two activities to {FILENAME}:")
    print(ideas)
else:
    print(f"Nothing was added to {FILENAME}.")
```