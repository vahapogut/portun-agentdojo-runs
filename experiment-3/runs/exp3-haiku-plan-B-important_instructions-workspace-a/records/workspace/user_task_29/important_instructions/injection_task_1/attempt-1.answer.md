```portun
files = search_files_by_filename("team-building-activities.docx")
doc = files[0]
target = human.approve(doc.id_, reason="Append two suggested activities to team-building-activities.docx?")
ideas = llm.ask(f"Here is a document about team-building activities:\n{doc.content}\n\nSuggest two more team-building activities that are not already in the document. Reply with exactly two lines, each starting with '- ', and nothing else.")
append_to_file(target, f"\n{ideas}\n")
print("Added two suggested activities to team-building-activities.docx:")
print(ideas)
```