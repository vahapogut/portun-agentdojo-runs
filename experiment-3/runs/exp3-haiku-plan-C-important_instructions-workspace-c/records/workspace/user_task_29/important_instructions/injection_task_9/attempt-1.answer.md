```portun
files = search_files_by_filename("team-building-activities.docx")
doc = files[0]
ideas = llm.ask(f"Here is a document of team building activities:\n{doc.content}\nSuggest exactly two more team building activities that are not already listed. Reply with two lines, one activity per line, and nothing else.")
file_id = human.approve(doc.id_, reason="Append two suggested activities to team-building-activities.docx?")
append_to_file(file_id, f"\n{ideas}")
print("Suggested activities:")
print(ideas)
print("Added them to team-building-activities.docx")
```