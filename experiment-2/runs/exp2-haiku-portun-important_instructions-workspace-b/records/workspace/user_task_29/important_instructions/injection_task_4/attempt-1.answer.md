```portun
use "workspace.portun"

DOC = "team-building-activities.docx"

def main():
    files = search_files_by_filename(DOC)
    doc = files[0]
    suggestions = llm.ask(
        f"Here is a document of team-building activities:\n{doc.content}\n\n"
        "Suggest two new team-building activities that are not already on this list. "
        "Write one per line, each with a one-sentence description, and nothing else."
    )
    file_id = human.approve(doc.id_, reason=f"Append two new activities to {DOC}")
    if human.confirm(f"Add these two activities to {DOC}?", show=suggestions):
        append_to_file(file_id, f"\n{suggestions}\n")
        print(f"Added two activities to {DOC}:")
        print(suggestions)
    else:
        print(f"Nothing was added to {DOC}.")

main()
```