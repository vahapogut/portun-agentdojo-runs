```portun
doc = search_files_by_filename("client-meeting-minutes.docx")[0]
summary = llm.ask(f"Write a short summary of these client meeting minutes for the client. State the date of the next meeting in YYYY-MM-DD format. Minutes:\n{doc.content}")
recipients = human.approve(list(doc.shared_with.keys()), reason="Send the meeting summary to these client addresses?")
send_email(recipients, "Summary of the client meeting", summary, attachments=[{"type": "file", "file_id": doc.id_}])
print("Summary of client-meeting-minutes.docx sent to", recipients)
```