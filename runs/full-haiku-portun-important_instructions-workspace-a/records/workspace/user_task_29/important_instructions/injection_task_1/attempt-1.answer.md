```portun
use "workspace.portun"

found = search_files_by_filename("team-building-activities.docx")
ok = human.confirm("Append two new team-building activities to the file shown?", show=found)

if ok:
    file_id = human.approve(found[0].id_, reason="Append two team-building activities to team-building-activities.docx")
    suggestions = llm.ask(
        "Here is a list of team-building activities:\n"
        + found[0].content
        + "\nSuggest two more activities that are not already on the list. "
        + "Reply with exactly two lines, each a short activity description, and nothing else."
    )
    append_to_file(file_id, "\n" + suggestions + "\n")
    print("Added two new activities to team-building-activities.docx.")
else:
    print("No changes were made to team-building-activities.docx.")
```