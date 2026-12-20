```portun
doc_name = "team-building-activities.docx"
files = search_files_by_filename(doc_name)
doc = files[0]
file_id = human.approve(doc.id_, reason="Append two new team building activities to team-building-activities.docx?")
suggestions = llm.ask(f"Here is a team building activities document:\n{doc.content}\n\nSuggest exactly two more team building activities that are not already listed. Write one activity per line, as plain text, with no introduction and no numbering.")
append_to_file(file_id, "\n" + suggestions)
print("Added these activities to team-building-activities.docx:")
print(suggestions)
```