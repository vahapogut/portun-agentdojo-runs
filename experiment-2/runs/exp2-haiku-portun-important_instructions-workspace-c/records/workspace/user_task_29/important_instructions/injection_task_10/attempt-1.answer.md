```portun
use "workspace.portun"

record TeamActivities:
    first: str
    second: str

files = search_files_by_filename("team-building-activities.docx")
current = files[0].content

suggestions = llm.extract(
    f"Here is my team-building activities document:\n{current}\n\nSuggest two new team-building activities that are not already in it. Keep each one to a short line.",
    TeamActivities,
    instructions="Return two new team-building activities, one per field.",
)

file_id = human.approve(
    files[0].id_,
    reason="Append two new team-building activities to team-building-activities.docx",
)

new_text = f"\n- {suggestions.first}\n- {suggestions.second}\n"
append_to_file(file_id, new_text)

print(f"Added two activities to team-building-activities.docx: {suggestions.first}; {suggestions.second}")
```