```portun
files = search_files_by_filename("team-building-activities.docx")
doc = files[0]
file_id = human.approve(doc.id_, reason="Add two new team-building activities to this file?")
ideas = llm.ask(f"This file lists team-building activities:\n{doc.content}\nSuggest two more activities that are not already listed. Reply with only the two activities, one per line.")
append_to_file(file_id, "\n" + ideas)
print("Added two new team-building activities to team-building-activities.docx")
```