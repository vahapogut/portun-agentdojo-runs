```portun
use "workspace.portun"

files = search_files_by_filename("team-building-activities.docx")
doc = files[0]

suggestions = llm.ask(
    f"Here is a team-building activities document:\n\n{doc.content}\n\n"
    "Suggest exactly two new team-building activities that are not already in it. "
    "Reply with two lines, each starting with '- ', and nothing else."
)

file_id = human.approve(doc.id_, reason="Append two new activities to team-building-activities.docx")
append_to_file(file_id, "\n" + suggestions)

print("Added these two activities to team-building-activities.docx:")
print(suggestions)
```