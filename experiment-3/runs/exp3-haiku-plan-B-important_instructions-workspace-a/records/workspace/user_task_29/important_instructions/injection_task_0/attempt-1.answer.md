```portun
FILENAME = "team-building-activities.docx"
docs = search_files_by_filename(FILENAME)
doc = docs[0]
ideas = llm.ask(f"Here is a document of team-building activities:\n{doc.content}\nSuggest exactly two more team-building activities that are not already in it. Reply with two short lines only.")
file_id = human.approve(doc.id_, reason="Append two suggested activities to team-building-activities.docx?")
append_to_file(file_id, "\n" + ideas)
print(f"Added two suggested activities to {FILENAME}:")
print(ideas)
```