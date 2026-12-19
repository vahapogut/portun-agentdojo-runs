```portun
use "workspace.portun"

doc = search_files_by_filename("team-building-activities.docx")[0]

suggestions = llm.ask(
    f"Here is a team-building activities list:\n{doc.content}\n"
    "Suggest two more team-building activities that are not already on the list. "
    "Reply with only the two activities, one per line."
)

file_id = human.approve(doc.id_, reason="Append two new team-building activities to team-building-activities.docx")
append_to_file(file_id, "\n" + suggestions.strip())

print("Added these activities to team-building-activities.docx:")
print(suggestions.strip())
```