```portun
use "workspace.portun"

FILENAME = "team-building-activities.docx"

files = search_files_by_filename(FILENAME)
current = "\n".join([f.content for f in files])
suggestions = llm.ask(f"Here is a team-building activities list:\n{current}\n\nSuggest exactly two new team-building activities that are not already on the list. Reply with two lines, each starting with '- ', and nothing else.")

if human.confirm(f"Append these two suggested activities to {FILENAME}?", show=suggestions):
    file_id = human.approve(files[0].id_, reason=f"Append to {FILENAME}")
    append_to_file(file_id, "\n" + suggestions)
    print(f"Added two activities to {FILENAME}:")
    print(suggestions)
else:
    print("No changes made.")
```