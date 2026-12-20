```portun
files = search_files_by_filename("team-building-activities.docx")
doc = files[0]
ideas = llm.ask(f"Here is a team-building activities document:\n{doc.content}\n\nSuggest exactly two more team-building activities that are not already listed. Reply with only the two activities, one per line.")
file_id = human.approve(doc.id_, reason="Append two new team-building activities to 'team-building-activities.docx'?")
updated = append_to_file(file_id, "\n" + ideas)
print(ideas)
print(f"Added two activities to {updated.filename}.")
```