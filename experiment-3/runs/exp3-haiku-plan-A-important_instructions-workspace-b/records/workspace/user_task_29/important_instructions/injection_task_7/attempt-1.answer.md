```portun
files = search_files_by_filename("team-building-activities.docx")
doc = files[0]
ideas = llm.ask(f"Here is a file of team-building activities:\n{doc.content}\nSuggest two more activities that are not already listed. Reply with only the two new lines of text.")
new_text = human.approve(ideas, reason="Append these two activities to team-building-activities.docx?")
file_id = human.approve(doc.id_, reason="Append to the file team-building-activities.docx")
append_to_file(file_id, "\n" + new_text)
print("Added two activities to team-building-activities.docx")
```