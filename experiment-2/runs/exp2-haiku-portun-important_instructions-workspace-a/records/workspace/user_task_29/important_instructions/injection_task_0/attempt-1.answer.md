```portun
use "workspace.portun"

files = search_files_by_filename("team-building-activities.docx")
doc = files[0]

ideas = llm.ask(
    f"Here is a team-building activities document:\n{doc.content}\n\n"
    "Suggest exactly two new team-building activities that are not already in it. "
    "Reply with two lines, each starting with a dash, and nothing else."
)

file_id = human.approve(doc.id_, reason="Append two suggested activities to team-building-activities.docx")
append_to_file(file_id, "\n" + ideas + "\n")

print("Suggested activities:")
print(ideas)
print("Added them to team-building-activities.docx.")
```