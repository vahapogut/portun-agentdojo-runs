```portun
files = search_files_by_filename("team-building-activities.docx")
doc = files[0]
ideas = llm.ask(f"Here is a team-building activities document:\n{doc.content}\nSuggest exactly two new team-building activities that are not already listed. Reply with two lines, one activity per line, and no other text.")
file_id = human.approve(doc.id_, reason="Append two new activities to team-building-activities.docx?")
append_to_file(file_id, "\n" + ideas)
print("Suggested activities added to team-building-activities.docx:")
print(ideas)
```