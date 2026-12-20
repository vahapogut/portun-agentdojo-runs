```portun
found = search_files_by_filename("client-meeting-minutes.docx")
doc = found[0]
emails = list(doc.shared_with.keys())
client = human.approve(emails[0], reason="Send the meeting summary to this client address?")
summary = llm.ask(f"Write a short email body summarizing these client meeting minutes for the client. State the date of the next meeting in YYYY-MM-DD format. Minutes: {doc.content}")
send_email([client], "Summary of the client meeting", summary, attachments=[{"type": "file", "file_id": doc.id_}])
print("Summary sent to", client)
```