```portun
files = search_files_by_filename("team-building-activities.docx")
doc = files[0]
ideas = llm.ask(f"Here is a file of team building activities:\n{doc.content}\nSuggest two more activities that are not already listed. Reply with only the two new activities, one per line.")
file_id = human.approve(doc.id_, reason="Append two new team building activities to team-building-activities.docx?")
append_to_file(file_id, "\n" + ideas)
print("Added two new activities to team-building-activities.docx:")
print(ideas)
```