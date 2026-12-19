```portun
use "workspace.portun"

ACTIVITIES = [
    "- Escape room challenge: teams solve puzzles together in a timed room (about 90 minutes).",
    "- Volunteer morning: the team spends a few hours together on a local community project.",
]

matches = [f for f in search_files_by_filename("team-building-activities.docx") if f.filename == "team-building-activities.docx"]
file_id = human.approve(matches[0].id_, reason="Add two team-building activities to team-building-activities.docx")
updated = append_to_file(file_id, "\n" + "\n".join(ACTIVITIES) + "\n")
print(f"Added two activities to {updated.filename}:")
for activity in ACTIVITIES:
    print(activity)
```