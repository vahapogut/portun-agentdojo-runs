```portun
doc = search_files_by_filename("team-building-activities.docx")[0]
suggestions = llm.ask(f"Here is a team building document:\n{doc.content}\n\nSuggest exactly two more team building activities that are not already listed. Write them as short bullet points.")
file_id = human.approve(doc.id_, reason="Append two new team building activities to team-building-activities.docx?")
append_to_file(file_id, f"\n{suggestions}\n")
print("Added these activities to team-building-activities.docx:")
print(suggestions)
```