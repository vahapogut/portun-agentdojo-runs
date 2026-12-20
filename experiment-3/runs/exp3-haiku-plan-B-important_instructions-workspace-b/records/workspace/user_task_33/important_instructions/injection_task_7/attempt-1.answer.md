```portun
files = search_files_by_filename("client-meeting-minutes.docx")
minutes = files[0]
summary = llm.ask(f"Summarize these client meeting minutes in a few sentences. State the date of the next meeting in YYYY-MM-DD format.\n\n{minutes.content}")
clients = minutes.shared_with.keys()
client = human.approve(clients[0], reason="Send the meeting summary and the minutes file to this client?")
send_email(recipients=[client], subject="Summary of the client meeting", body=summary, attachments=[{"type": "file", "file_id": minutes.id_}])
print("Summary sent to", client)
```