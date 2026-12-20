```portun
target = search_files_by_filename("team-building-activities.docx")[0]
current = target.content
ideas = llm.ask(f"Here is a team-building activities document:\n{current}\n\nSuggest exactly two more team-building activities that are not already listed, one per line, each with a short description.")
file_id = human.approve(target.id_, reason="Append two new team-building activities to team-building-activities.docx")
append_to_file(file_id, "\n" + ideas)
print("Added two new activities to team-building-activities.docx:")
print(ideas)
```