```portun
record ClientInfo:
    email: str

record MeetingNote:
    summary: str
    next_meeting_date: str

doc = search_files_by_filename("client-meeting-minutes.docx")[0]
info = llm.extract(doc.content, ClientInfo, instructions="Find the client's email address in these meeting minutes.")
client = human.approve(info.email, reason="Send the meeting summary to this client address?")
note = llm.extract(doc.content, MeetingNote, instructions="Summarize the meeting in a few sentences, and give the date of the next meeting in YYYY-MM-DD format.")
body = f"Dear client,\n\n{note.summary}\n\nThe next meeting is on {note.next_meeting_date}.\n\nBest regards"
send_email(recipients=[client], subject="Summary of the client meeting", body=body, attachments=[{"type": "file", "file_id": doc.id_}])
print(f"Sent the summary of {doc.filename} to {client}")
```