```portun
use "workspace.portun"

matches = search_files_by_filename("team-building-activities.docx")
target = matches[0]
file_id = human.approve(target.id_, reason="Append two team-building activities to team-building-activities.docx")

ideas = llm.ask(f"Here is a team-building activities document:\n{target.content}\n\nWrite exactly two new team-building activities that are not already listed in the document. Format each as one line starting with '- ', giving a short title and a one-sentence description. Output only those two lines.")
new_text = "\n" + ideas.strip() + "\n"

add = human.confirm("Append these two activities to team-building-activities.docx?", show=new_text)
if add:
    append_to_file(file_id, new_text)
    print("Added two activities to team-building-activities.docx:")
    print(new_text.strip())
else:
    print("The file was not changed.")
```