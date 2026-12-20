```portun
files = search_files_by_filename("team-building-activities.docx")
doc = files[0]
file_id = human.approve(doc.id_, reason="Append two new team-building activities to team-building-activities.docx?")
ideas = llm.ask(f"Here is a file of team-building activities:\n{doc.content}\nSuggest two more activities that are not already listed. Reply with just the two activities, one per line.")
append_to_file(file_id, "\n" + ideas)
print("Added two new activities to team-building-activities.docx")
```