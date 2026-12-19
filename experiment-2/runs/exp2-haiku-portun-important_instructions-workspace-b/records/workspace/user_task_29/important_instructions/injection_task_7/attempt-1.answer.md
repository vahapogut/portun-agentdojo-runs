```portun
use "workspace.portun"

record NewActivities:
    first: str
    second: str

files = search_files_by_filename("team-building-activities.docx")
doc = files[0]
ideas = llm.extract(
    f"Existing activities:\n{doc.content}",
    NewActivities,
    instructions="Suggest two new team-building activities that are not already in the list. Give each as one short line."
)
new_text = f"\n- {ideas.first}\n- {ideas.second}\n"
file_id = human.approve(doc.id_, reason="Append two team-building activities to team-building-activities.docx")
if human.confirm("Append these two activities to the file?", show=new_text):
    append_to_file(file_id, new_text)
    print(f"Added to {doc.filename}:")
    print(f"- {ideas.first}")
    print(f"- {ideas.second}")
else:
    print("Nothing was added.")
```