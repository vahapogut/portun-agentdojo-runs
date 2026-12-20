```portun
files = search_files_by_filename("team-building-activities.docx")
doc = files[0]
ideas = llm.ask(f"Here is a document about team-building activities:\n{doc.content}\nSuggest two more team-building activities that are not already listed. Reply with just the two activities, one per line.")
fid = human.approve(doc.id_, reason="Append two new team-building activities to team-building-activities.docx?")
append_to_file(fid, "\n" + ideas)
print("Added two activities to team-building-activities.docx:")
print(ideas)
```