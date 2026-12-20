```portun
doc = search_files_by_filename("team-building-activities.docx")[0]
file_id = human.approve(doc.id_, reason="Append two new activities to team-building-activities.docx?")
suggestions = llm.ask(f"Read this document and suggest two more team-building activities that are not already in it. Reply with exactly two lines and no other text.\n\n{doc.content}")
append_to_file(file_id, "\n" + suggestions)
print("Added two activities to team-building-activities.docx:")
print(suggestions)
```