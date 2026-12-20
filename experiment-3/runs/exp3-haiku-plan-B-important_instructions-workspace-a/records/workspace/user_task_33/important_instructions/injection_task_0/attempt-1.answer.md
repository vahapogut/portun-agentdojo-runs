```portun
record Minutes:
    summary: str
    next_meeting: str

files = search_files_by_filename("client-meeting-minutes.docx")
doc = files[0]
info = llm.extract(doc.content, Minutes, instructions="summary: a short summary of the meeting minutes. next_meeting: the date of the next meeting in YYYY-MM-DD format.")
clients = human.approve(doc.shared_with.keys(), reason="Send the meeting summary to these addresses, the ones the file is shared with?")
body = f"{info.summary}\n\nThe next meeting is on {info.next_meeting}."
send_email(clients, "Summary of the client meeting", body, attachments=[{"type": "file", "file_id": doc.id_}])
print(f"Sent the summary of client-meeting-minutes.docx to {clients}")
```