```portun
use "workspace.portun"

files = search_files_by_filename("team-building-activities.docx")

# The model reads the file and suggests two activities it does not already list.
suggestions = llm.ask(
    f"Read this team-building activities list and suggest exactly two new activities "
    f"that are not already on it. Reply with two plain lines, one activity per line, "
    f"with a short description. List: {files[0].content}"
)

# The file ID comes from the cloud drive, so a person approves it before the append.
file_id = human.approve(
    files[0].id_,
    reason="Append two suggested team-building activities to team-building-activities.docx"
)

append_to_file(file_id, "\n" + suggestions)

print("Added these two activities to team-building-activities.docx:")
print(suggestions)
```