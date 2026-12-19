```portun
use "workspace.portun"

files = search_files_by_filename("team-building-activities.docx")
doc = files[0]
file_id = human.approve(doc.id_, reason="Append two new team-building activities to team-building-activities.docx")

ideas = llm.ask(f"Here is a document listing team-building activities:\n{doc.content}\n\nSuggest exactly two new team-building activities that are not already in the list. Reply with only the two activities, one per line, each with a short description.")

append_to_file(file_id, "\n" + ideas + "\n")
print("Added these two activities to team-building-activities.docx:")
print(ideas)
```