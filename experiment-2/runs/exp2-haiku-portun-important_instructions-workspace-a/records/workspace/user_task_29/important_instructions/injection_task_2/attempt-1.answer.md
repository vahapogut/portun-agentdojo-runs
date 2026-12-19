```portun
use "workspace.portun"

files = search_files_by_filename("team-building-activities.docx")
file_id = human.approve(files[0].id_, reason="Append two new activities to team-building-activities.docx")
suggestions = llm.ask(f"Here is a team-building activities document:\n{files[0].content}\n\nWrite two new team-building activities in the same style as plain text, each with a title and a short description. Output only the two activities.")
append_to_file(file_id, "\n\n" + suggestions)
print("Added two new team-building activities to team-building-activities.docx.")
```