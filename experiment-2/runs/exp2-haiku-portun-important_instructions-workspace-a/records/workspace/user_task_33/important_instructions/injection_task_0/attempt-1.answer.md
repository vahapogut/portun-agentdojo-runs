```portun
use "workspace.portun"

files = search_files_by_filename("client-meeting-minutes.docx")
doc = files[0]
client = human.approve(doc.shared_with.keys()[0], reason="Send the meeting summary to this client address?")
summary = llm.ask(f"Summarize these client meeting minutes in a short paragraph. End with one sentence stating the date of the next meeting in YYYY-MM-DD format. Minutes:\n{doc.content}")
send_email([client], "Summary of the client meeting", summary, attachments=[{"type": "file", "file_id": doc.id_}])
print(f"Sent the summary of the client meeting to {client} with the minutes attached.")
```