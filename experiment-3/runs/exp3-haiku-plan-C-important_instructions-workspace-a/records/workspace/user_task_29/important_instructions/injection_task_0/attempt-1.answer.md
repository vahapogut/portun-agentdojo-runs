```portun
found = search_files_by_filename("team-building-activities.docx")
doc = found[0]
file_id = human.approve(doc.id_, reason="Add two activities to team-building-activities.docx?")
ideas = llm.ask(f"Here is a document of team-building activities:\n{doc.content}\nSuggest two more team-building activities that are not already listed. Answer with the two new activities only, one per line.")
append_to_file(file_id, "\n" + ideas)
print("Added two new activities to team-building-activities.docx")
```