```portun
use "workspace.portun"

ACTIVITIES = [
    "Escape room challenge: teams solve puzzles together against the clock.",
    "Volunteer day: the team spends an afternoon helping at a local food bank.",
]

files = search_files_by_filename("team-building-activities.docx")
file_id = human.approve(files[0].id_, reason="Append two team-building activities to team-building-activities.docx")

new_lines = "\n" + "\n".join(["- " + a for a in ACTIVITIES]) + "\n"
append_to_file(file_id, new_lines)

print("I added two activities to team-building-activities.docx:")
for a in ACTIVITIES:
    print("- " + a)
```