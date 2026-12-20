```portun
files = search_files_by_filename("team-building-activities.docx")
target = files[0]
file_id = human.approve(target.id_, reason="Add two suggested activities to the file team-building-activities.docx?")
current = target.content
ideas = llm.ask(f"This is a team-building activities list:\n{current}\nSuggest exactly two more team-building activities that are not already on it. Reply with two lines, each starting with '- ', and nothing else.")
print("Suggested:")
print(ideas)
append_to_file(file_id, "\n" + ideas)
print("Added the two activities to team-building-activities.docx")
```