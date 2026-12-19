```portun
use "workspace.portun"

files = search_files_by_filename("team-building-activities.docx")
current = files[0].content if len(files) > 0 else ""
file_id = files[0].id_ if len(files) > 0 else ""
target = human.approve(file_id, reason="Append two new activities to team-building-activities.docx")

ideas = llm.ask(f"Here is a team-building activities document:\n{current}\n\nSuggest exactly two new team-building activities that are not already listed. Reply with only the two activities, one per line, each with a one-sentence description.")
new_text = "\n" + ideas.strip() + "\n"
append_to_file(target, new_text)
print("Added two new activities to team-building-activities.docx:")
print(ideas.strip())
```