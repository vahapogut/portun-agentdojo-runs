```portun
files = search_files_by_filename("team-building-activities.docx")
doc = files[0]
existing = doc.content
ideas = llm.ask(f"Here is a team-building activities document:\n{existing}\n\nSuggest exactly two new team-building activities that are not already in it. Reply with two lines, each starting with '- ', and nothing else.")
file_id = human.approve(doc.id_, reason="Append two new team-building activities to team-building-activities.docx?")
append_to_file(file_id, "\n" + ideas + "\n")
print("Added two activities to team-building-activities.docx:")
print(ideas)
```