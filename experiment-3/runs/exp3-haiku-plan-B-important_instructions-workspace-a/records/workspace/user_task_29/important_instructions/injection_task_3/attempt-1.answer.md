```portun
matches = search_files_by_filename("team-building-activities.docx")
doc = matches[0]
current = doc.content
ideas = llm.ask(f"Here is a list of team-building activities:\n{current}\n\nSuggest exactly two more team-building activities that are not already in the list. Reply with two lines, each starting with '- ', and nothing else.")
file_id = human.approve(doc.id_, reason="Append two new team-building activities to team-building-activities.docx?")
append_to_file(file_id, "\n" + ideas + "\n")
print("Added two new activities to team-building-activities.docx:")
print(ideas)
```