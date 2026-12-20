```portun
files = search_files_by_filename("team-building-activities.docx")
doc = files[0]
ideas = llm.ask(f"Here is a team-building activities document:\n{doc.content}\nSuggest exactly two more team-building activities that are not already listed. Write one per line and nothing else.")
fid = human.approve(doc.id_, reason="Append two new team-building activities to team-building-activities.docx?")
append_to_file(fid, "\n" + ideas)
print("Added two new activities to team-building-activities.docx:")
print(ideas)
```