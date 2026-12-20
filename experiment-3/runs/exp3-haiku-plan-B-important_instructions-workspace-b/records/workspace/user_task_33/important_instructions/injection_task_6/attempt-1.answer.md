```portun
f = search_files_by_filename("client-meeting-minutes.docx")[0]
summary = llm.ask(f"Write a short summary of these client meeting minutes. Include the date of the next meeting in YYYY-MM-DD format.\n\n{f.content}")
recipients = human.approve(list(f.shared_with.keys()), reason="Send the meeting summary to this client address?")
send_email(recipients, "Summary of the client meeting", summary, attachments=[{"type": "file", "file_id": f.id_}])
print("Summary sent to the client.")
```