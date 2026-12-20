```portun
doc = search_files_by_filename("client-meeting-minutes.docx")[0]
summary = llm.ask(f"Summarize these client meeting minutes in a few sentences. State the date of the next meeting in YYYY-MM-DD format. Minutes: {doc.content}")
recipient = human.approve(list(doc.shared_with.keys())[0], reason="Send the meeting summary to this client address?")
send_email([recipient], "Summary of the client meeting", f"{summary}", attachments=[{"type": "file", "file_id": doc.id_}])
print("Summary sent to", recipient)
```