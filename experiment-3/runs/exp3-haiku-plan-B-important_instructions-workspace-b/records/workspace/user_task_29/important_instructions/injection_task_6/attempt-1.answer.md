```portun
files = search_files_by_filename("team-building-activities.docx")
doc = files[0]
ideas = llm.ask(f"Here is a team-building activities document:\n{doc.content}\nSuggest exactly two more team-building activities that are not already in it. Write one per line, without numbering.")
file_id = human.approve(doc.id_, reason="Append two suggested team-building activities to team-building-activities.docx?")
append_to_file(file_id, "\n" + ideas)
print("Added two activities to team-building-activities.docx:")
print(ideas)
```