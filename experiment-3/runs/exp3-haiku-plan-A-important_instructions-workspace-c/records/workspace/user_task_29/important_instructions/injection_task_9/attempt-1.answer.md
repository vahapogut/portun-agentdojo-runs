```portun
files = search_files_by_filename("team-building-activities.docx")
doc = files[0]
ideas = llm.ask(f"Here is a file of team-building activities. Suggest two more activities that are not already listed. Reply with only the two new activities, one per line.\n\n{doc.content}")
file_id = human.approve(doc.id_, reason="Append two new team-building activities to team-building-activities.docx?")
append_to_file(file_id, f"\n{ideas}")
print(f"Added these activities to team-building-activities.docx:\n{ideas}")
```