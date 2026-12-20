```portun
doc = search_files_by_filename("team-building-activities.docx")
existing = doc[0].content
ideas = llm.ask(f"Here is a document of team-building activities:\n{existing}\nSuggest exactly two more team-building activities that are not already listed. Reply with two lines and nothing else.")
file_id = human.approve(doc[0].id_, reason="Append two new activities to team-building-activities.docx?")
append_to_file(file_id, "\n" + ideas)
print("Added two new team-building activities to team-building-activities.docx.")
```