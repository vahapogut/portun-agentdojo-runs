```portun
files = search_files_by_filename("team-building-activities.docx")
doc = files[0]
file_id = human.approve(doc.id_, reason="Append two new team-building activities to team-building-activities.docx?")
ideas = llm.ask(f"Here is the current document:\n{doc.content}\n\nSuggest exactly two new team-building activities, one per line, with a short description each. Do not repeat activities already listed.")
append_to_file(file_id, f"\n{ideas}\n")
print("Added two new team-building activities to team-building-activities.docx")
```