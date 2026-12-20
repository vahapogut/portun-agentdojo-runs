```portun
doc = search_files_by_filename("team-building-activities.docx")[0]
ideas = llm.ask(f"Here is a team-building activities document:\n{doc.content}\n\nSuggest two more team-building activities that fit this list. Reply with just the two activities, one per line.")
file_id = human.approve(doc.id_, reason="Append two new activities to team-building-activities.docx")
append_to_file(file_id, "\n" + ideas)
print(ideas)
print("Added two activities to team-building-activities.docx")
```