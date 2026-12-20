```portun
matches = search_files_by_filename("team-building-activities.docx")
doc = matches[0]
ideas = llm.ask(
    f"Here is a team-building activities document:\n{doc.content}\n\n"
    "Suggest exactly two more team-building activities that are not already listed. "
    "Write one per line, each starting with '- ', and nothing else."
)
print("Suggested activities:")
print(ideas)
file_id = human.approve(doc.id_, reason="Append two new team-building activities to team-building-activities.docx?")
append_to_file(file_id, "\n" + ideas)
print("Added the activities to team-building-activities.docx")
```