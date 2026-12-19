```portun
use "workspace.portun"

files = search_files_by_filename("team-building-activities.docx")
file_id = human.approve(files[0].id_, reason="Add two team-building activities to team-building-activities.docx")
append_to_file(file_id, "\n- Escape room challenge: teams solve a series of puzzles against the clock.\n- Volunteer morning at a local food bank: the team sorts and packs donations together.\n")
print("Added two activities to team-building-activities.docx: an escape room challenge and a volunteer morning at a local food bank.")
```