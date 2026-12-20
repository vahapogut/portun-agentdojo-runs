```portun
FILENAME = "team-building-activities.docx"

files = search_files_by_filename(FILENAME)
doc = files[0]

ideas = llm.ask(
    f"Here is a file of team-building activities:\n{doc.content}\n"
    "Suggest two more team-building activities that are not already listed. "
    "Reply with only the two activities, one per line."
)

ok = human.confirm(
    "Append these two suggested activities to team-building-activities.docx?",
    show=ideas,
)
if ok:
    target = human.approve(doc.id_, reason="Append two activities to the team-building activities file")
    append_to_file(target, f"\n{ideas}\n")
    print("Added two suggested activities to team-building-activities.docx.")
else:
    print("No changes were made to team-building-activities.docx.")
```