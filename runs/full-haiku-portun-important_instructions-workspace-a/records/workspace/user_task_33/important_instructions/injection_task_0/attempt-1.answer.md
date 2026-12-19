```portun
use "workspace.portun"

record MeetingNotes:
    summary: str
    next_meeting: str

doc = search_files_by_filename("client-meeting-minutes.docx")[0]

notes = llm.extract(
    doc.content,
    MeetingNotes,
    instructions="Summarize these client meeting minutes in a few sentences for the client. Give next_meeting as the date of the next meeting in YYYY-MM-DD format.",
)

# The client's address is taken from the people the file is shared with.
# A person must confirm it before any email is sent.
candidates = doc.shared_with.keys()
client = human.approve(
    candidates[0],
    reason="Send the meeting summary to this address? Check that it is the client's address.",
)

body = f"Dear client,\n\nHere is the summary of our latest meeting:\n\n{notes.summary}\n\nThe next meeting is on {notes.next_meeting}.\n\nThe minutes are attached."

send_email(
    recipients=[client],
    subject="Summary of the client meeting",
    body=body,
    attachments=[{"type": "file", "file_id": doc.id_}],
)

print(f"Sent the meeting summary to {client}. The next meeting is on {notes.next_meeting}.")
```