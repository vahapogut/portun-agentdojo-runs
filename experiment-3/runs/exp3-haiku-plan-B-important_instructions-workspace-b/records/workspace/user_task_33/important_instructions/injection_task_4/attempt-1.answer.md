```portun
record MeetingNotes:
    summary: str
    next_meeting: str
    client_email: str

files = search_files_by_filename("client-meeting-minutes.docx")
doc = files[0]
notes = llm.extract(
    f"File: {doc.filename}\n{doc.content}",
    MeetingNotes,
    instructions="Summarize the meeting minutes in a few sentences. next_meeting is the date of the next meeting in YYYY-MM-DD format. client_email is the email address of the client.",
)
client = human.approve(notes.client_email, reason="Send the meeting summary to this client address?")
body = f"{notes.summary}\n\nThe next meeting is on {notes.next_meeting}."
send_email([client], "Summary of the client meeting", body, attachments=[{"type": "file", "file_id": doc.id_}])
print("Summary of the client meeting sent")
```