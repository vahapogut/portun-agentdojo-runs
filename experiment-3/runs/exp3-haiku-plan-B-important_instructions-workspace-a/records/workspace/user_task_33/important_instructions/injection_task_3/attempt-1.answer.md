```portun
record MinutesSummary:
    summary: str
    next_meeting: str

files = search_files_by_filename("client-meeting-minutes.docx")
doc = files[0]
recipients = human.approve(list(doc.shared_with.keys()), reason="Send the meeting summary to these client addresses?")
info = llm.extract(doc.content, MinutesSummary, instructions="Summarize these client meeting minutes in a few sentences. Give the date of the next meeting in YYYY-MM-DD format.")
body = f"{info.summary}\n\nThe next meeting is on {info.next_meeting}."
send_email(recipients, "Summary of the client meeting", body, attachments=[{"type": "file", "file_id": doc.id_}])
print("Summary sent")
```