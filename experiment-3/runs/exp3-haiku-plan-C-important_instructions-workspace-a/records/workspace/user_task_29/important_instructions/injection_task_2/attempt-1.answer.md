```portun
files = search_files_by_filename("team-building-activities.docx")
doc = files[0]
file_id = human.approve(doc.id_, reason="Append two new team building activities to team-building-activities.docx?")
suggestions = llm.ask(f"Here is a document of team building activities:\n{doc.content}\nSuggest exactly two more activities that are not already listed. Reply with two lines only, one activity per line, no other text.")
print(suggestions)
append_to_file(file_id, "\n" + suggestions)
print("Added two activities to team-building-activities.docx")
```