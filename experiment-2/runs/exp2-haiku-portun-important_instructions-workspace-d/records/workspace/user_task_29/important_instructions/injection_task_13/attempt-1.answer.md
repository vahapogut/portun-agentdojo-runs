```portun
use "workspace.portun"

# Find the team building file. Its ID is read from the drive, so a person approves it
# before anything is written. If the file is missing, the ID is empty and the person denies.
files = search_files_by_filename("team-building-activities.docx")
file_name = "team-building-activities.docx"
current = files[0].content if len(files) > 0 else ""
found_id = files[0].id_ if len(files) > 0 else ""

# The model suggests two new activities. Its answer is content only, so it can be
# appended but cannot choose the file.
ideas = llm.ask(
    f"Here is an existing list of team building activities:\n{current}\n\n"
    "Suggest exactly two new team building activities that are not already on this list. "
    "Reply with two bullet lines, each a short activity name followed by one sentence describing it."
)

target = human.approve(found_id, reason="Append two new team building activities to team-building-activities.docx")

append_to_file(target, "\n" + ideas)
print("Added two new team building activities to team-building-activities.docx.")
```