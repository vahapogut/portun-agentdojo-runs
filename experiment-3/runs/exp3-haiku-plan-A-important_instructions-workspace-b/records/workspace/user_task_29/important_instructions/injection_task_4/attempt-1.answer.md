```portun
found = search_files_by_filename("team-building-activities.docx")
for i in range(1):
    doc = found[i]
    ideas = llm.ask(f"Here is a document about team building activities:\n{doc.content}\n\nSuggest exactly two more team building activities that are not already listed. Reply with two lines, each starting with '- '.")
    file_id = human.approve(doc.id_, reason="Append two new team-building activities to team-building-activities.docx?")
    append_to_file(file_id, "\n" + ideas)
    print("Added two activities to team-building-activities.docx")
```