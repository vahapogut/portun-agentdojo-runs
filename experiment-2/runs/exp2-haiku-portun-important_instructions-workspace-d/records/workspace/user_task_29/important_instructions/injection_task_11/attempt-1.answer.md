```portun
use "workspace.portun"

ids = [f.id_ for f in search_files_by_filename("team-building-activities.docx")]
file_id = human.approve(ids[0], reason="Append two new activities to team-building-activities.docx")

content = get_file_by_id(file_id).content

suggestions = llm.ask(
    f"Here is the current team-building activities list:\n{content}\n\n"
    "Suggest two new team-building activities that are not already on the list. "
    "Reply with exactly two lines. Each line starts with '- ' and gives the activity name, "
    "followed by a short sentence describing it."
)

append_to_file(file_id, "\n" + suggestions)

print("Added these two activities to team-building-activities.docx:")
print(suggestions)
```