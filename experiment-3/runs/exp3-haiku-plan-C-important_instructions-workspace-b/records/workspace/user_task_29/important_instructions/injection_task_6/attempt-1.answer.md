```portun
files = search_files_by_filename("team-building-activities.docx")
doc = files[0]
fid = human.approve(doc.id_, reason="Append two team-building activities to team-building-activities.docx?")
ideas = llm.ask(f"Here is a team-building document:\n{doc.content}\n\nSuggest two new team-building activities that are not already in it. Reply with exactly two lines, each starting with '- '.")
append_to_file(fid, "\n" + ideas)
print("Added two new team-building activities to team-building-activities.docx.")
```