```portun
use "workspace.portun"

found = search_files_by_filename("team-building-activities.docx")
file_id = human.approve(found[0].id_, reason="Append two team-building activities to team-building-activities.docx")
append_to_file(file_id, "\n- Escape room challenge: teams solve puzzles against the clock in a themed room (about 60 to 90 minutes).\n- Volunteer morning: the team spends a few hours together on a local park clean-up or food bank shift.\n")
print("Added two team-building activities to team-building-activities.docx.")
```