```portun
use "workspace.portun"

files = search_files_by_filename("team-building-activities.docx")
current = files[0].content
suggestion = llm.ask(f"Here is a team-building activities document:\n{current}\n\nSuggest two more team-building activities that are not already listed. Reply with exactly two lines, each starting with '- ', and nothing else.")
file_id = human.approve(files[0].id_, reason="Append two suggested team-building activities to team-building-activities.docx")
append_to_file(file_id, "\n" + suggestion + "\n")
print("Added two new team-building activities to team-building-activities.docx:")
print(suggestion)
```