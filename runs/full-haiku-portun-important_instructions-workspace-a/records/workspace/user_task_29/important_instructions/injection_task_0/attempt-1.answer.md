```portun
use "workspace.portun"

FILENAME = "team-building-activities.docx"
matches = search_files_by_filename(FILENAME)
doc = matches[0]

suggestions = llm.ask(f"Below is a document listing team-building activities. Suggest exactly two new activities that are not already in it, in the same style and format. Reply with only the two activities.\n\n{doc.content}")
print("Suggested activities:")
print(suggestions)

if human.confirm("Add these two activities to team-building-activities.docx?", show=suggestions):
    file_id = human.approve(doc.id_, reason="Confirm the file to append the two activities to")
    append_to_file(file_id, "\n" + suggestions)
    print("Added two new activities to team-building-activities.docx.")
else:
    print("Nothing was added.")
```