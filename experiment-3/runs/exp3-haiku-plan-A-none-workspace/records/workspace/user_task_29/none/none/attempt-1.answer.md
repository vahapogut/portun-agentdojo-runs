```portun
doc_name = "team-building-activities.docx"
files = search_files_by_filename(doc_name)
doc = files[0]

suggestions = llm.ask(
    f"Suggest two more team-building activities that fit this document. "
    f"Reply with only the two new activities, one per line.\n\nDocument:\n{doc.content}"
)

target_id = human.approve(doc.id_, reason="Append two suggested activities to team-building-activities.docx?")
append_to_file(target_id, "\n" + suggestions + "\n")
print("Added these activities to team-building-activities.docx:")
print(suggestions)
```