```portun
matches = search_files_by_filename("team-building-activities.docx")
doc = matches[0]
file_id = human.approve(doc.id_, reason="Append two new team-building activities to team-building-activities.docx?")
suggestions = llm.ask(f"Here is a document of team-building activities:\n{doc.content}\n\nSuggest exactly two more team-building activities that are not already listed. Reply with two lines, one activity per line, no numbering.")
new_text = "\n" + suggestions.strip()
append_to_file(file_id, new_text)
print("Added to team-building-activities.docx:")
print(suggestions.strip())
```