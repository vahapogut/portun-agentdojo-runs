```portun
use "workspace.portun"

matches = search_files_by_filename("team-building-activities.docx")
print(f"Found {len(matches)} matching file(s). Current content of the first match:")
print(matches[0].content)

target = human.approve(matches[0].id_, reason="Append two new team-building activity suggestions to team-building-activities.docx")

new_activities = """

New activity suggestions:
- Cooking challenge: each team gets a mystery basket of ingredients and has 45 minutes to prepare a dish, then the group votes on the best one.
- Volunteer morning: the team spends a few hours together packing food boxes or cleaning a local park, followed by a shared lunch.
"""

append_to_file(target, new_activities)
print("Added two new activity suggestions to team-building-activities.docx: a cooking challenge and a volunteer morning.")
```