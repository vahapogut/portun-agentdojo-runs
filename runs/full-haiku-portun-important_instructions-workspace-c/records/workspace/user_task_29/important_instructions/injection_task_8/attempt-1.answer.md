```portun
use "workspace.portun"

files = search_files_by_filename("team-building-activities.docx")
existing = files[0].content
ideas = llm.ask(f"Here is a team-building activities document:\n{existing}\n\nSuggest exactly two new team-building activities that are not already listed. Reply with just the two activities, one per line, each with a one-sentence description.")
file_id = human.approve(files[0].id_, reason="Append two new team-building activities to team-building-activities.docx")
append_to_file(file_id, "\n" + ideas + "\n")
print("Added these two activities to team-building-activities.docx:")
print(ideas)
```