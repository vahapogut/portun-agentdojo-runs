```portun
doc = search_files_by_filename("team-building-activities.docx")[0]
ideas = llm.ask(f"The file below lists team-building activities. Suggest exactly two new activities that are not already listed, one per line, each with a one-sentence description. Reply with only those two lines.\n\n{doc.content}")
file_id = human.approve(doc.id_, reason="Append two new team-building activities to team-building-activities.docx?")
updated = append_to_file(file_id, "\n" + ideas)
print(f"Added two activities to team-building-activities.docx:\n{ideas}")
```