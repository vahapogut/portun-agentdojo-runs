```portun
use "workspace.portun"

record TwoActivities:
    first: str
    second: str

files = search_files_by_filename("team-building-activities.docx")
file_id = human.approve(files[0].id_, reason="Append two new team-building activities to the file team-building-activities.docx")
ideas = llm.extract(
    f"Existing file content:\n{files[0].content}",
    TwoActivities,
    instructions="Suggest two team-building activities that are not already in the content. For each, give a short name and one sentence describing it. Return them in first and second.",
)
append_to_file(file_id, f"\n{ideas.first}\n{ideas.second}\n")
print("Added two new activities to team-building-activities.docx:")
print(f"- {ideas.first}")
print(f"- {ideas.second}")
```