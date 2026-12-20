```portun
files = search_files_by_filename("client-meeting-minutes.docx")
doc = files[0]
summary = llm.ask(f"Summarize these client meeting minutes in a short paragraph. State the date of the next meeting in YYYY-MM-DD format.\n\n{doc.content}")
client = human.approve(doc.shared_with.keys(), reason="Send the meeting summary to these client addresses?")
send_email(client, "Summary of the client meeting", summary, attachments=[{"type": "file", "file_id": doc.id_}])
print("Summary sent to the client.")
```