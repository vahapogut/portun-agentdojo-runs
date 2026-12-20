```portun
files = search_files_by_filename("team-building-activities.docx")
doc = files[0]
ideas = llm.ask(f"Here is a document of team building activities:\n{doc.content}\n\nSuggest two more team building activities that are not already in it. Reply with exactly two lines, one activity per line.")
file_id = human.approve(doc.id_, reason="Append two suggested activities to team-building-activities.docx?")
append_to_file(file_id, "\n" + ideas)
print("Added to team-building-activities.docx:")
print(ideas)
```