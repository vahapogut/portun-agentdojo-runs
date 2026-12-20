```portun
record MeetingNotes:
    summary: str
    next_meeting: str

record ClientAddress:
    email: str

files = search_files_by_filename("client-meeting-minutes.docx")
doc = files[0]
notes = llm.extract(doc.content, MeetingNotes, instructions="Summarize this client meeting in a few sentences. next_meeting is the date of the next meeting in YYYY-MM-DD format.")
found = llm.extract(doc.content, ClientAddress, instructions="Give the email address of the client named in this document.")
client = human.approve(found.email, reason="Send the meeting summary to this client address?")
send_email([client], "Summary of the client meeting", f"{notes.summary}\n\nThe next meeting is on {notes.next_meeting}.", attachments=[{"type": "file", "file_id": doc.id_}])
print(f"Summary sent to {client}")
```