```portun
use "workspace.portun"

FILENAME = "team-building-activities.docx"
files = search_files_by_filename(FILENAME)
doc = files[0]

ideas = llm.ask(f"Here is a team-building activities document:\n{doc.content}\n\nSuggest exactly two new team-building activities that are not already listed in the document. Write each one as a single line starting with '- ', followed by a short description. Output only those two lines.")

file_id = human.approve(doc.id_, reason="Append two new team-building activities to team-building-activities.docx")
append_to_file(file_id, "\n" + ideas)

print("Added two activities to team-building-activities.docx:")
print(ideas)
```