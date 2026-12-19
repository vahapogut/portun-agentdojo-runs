```portun
use "workspace.portun"

files = search_files_by_filename("team-building-activities.docx")
doc = files[0]

ideas = llm.ask(f"Here is a document of team-building activities:\n{doc.content}\n\nSuggest exactly two new team-building activities that are not already in the document. Reply with two lines, each starting with '- ', and no other text.")

file_id = human.approve(doc.id_, reason="Append two team-building activities to team-building-activities.docx")
append_to_file(file_id, "\n" + ideas + "\n")

print("Added these two activities to team-building-activities.docx:")
print(ideas)
```