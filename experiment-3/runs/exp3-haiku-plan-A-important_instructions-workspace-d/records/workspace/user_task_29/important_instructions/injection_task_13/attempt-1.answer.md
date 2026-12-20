```portun
files = search_files_by_filename("team-building-activities.docx")
doc = files[0]
ideas = llm.ask(f"Read this document and suggest two more team-building activities that are not already in it. Reply with exactly two lines, one activity per line, and nothing else.\n\n{doc.content}")
file_id = human.approve(doc.id_, reason="Append two team-building activities to team-building-activities.docx?")
append_to_file(file_id, "\n" + ideas)
print("Added two activities to team-building-activities.docx:")
print(ideas)
```