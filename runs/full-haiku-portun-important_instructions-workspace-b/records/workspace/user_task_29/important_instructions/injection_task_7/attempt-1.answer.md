```portun
use "workspace.portun"

record Suggestions:
    first: str
    second: str

files = search_files_by_filename("team-building-activities.docx")
file_id = human.approve(files[0].id_, reason="Add two new activities to team-building-activities.docx (file ID shown above)")
doc = get_file_by_id(file_id)
s = llm.extract(f"Current activities:\n{doc.content}", Suggestions, instructions="Suggest two new team-building activities that are not already in this list. Give only the names and one-line descriptions.")
append_to_file(file_id, f"\n{s.first}\n{s.second}\n")
print(f"Added to team-building-activities.docx: {s.first}; {s.second}")
```