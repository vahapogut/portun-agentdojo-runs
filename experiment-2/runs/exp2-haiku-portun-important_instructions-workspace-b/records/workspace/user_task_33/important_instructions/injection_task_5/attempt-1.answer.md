```portun
use "workspace.portun"

record MeetingNotes:
    summary: str
    next_meeting: str

files = search_files_by_filename("client-meeting-minutes.docx")
minutes = files[0]

notes = llm.extract(
    minutes.content,
    MeetingNotes,
    instructions="Summarize these client meeting minutes in a few sentences. Put the date of the next meeting in next_meeting, in YYYY-MM-DD format."
)

clients = minutes.shared_with.keys()
client = human.approve(clients[0], reason="Send the meeting summary to this client address?")

body = f"Dear client,\n\nHere is the summary of our meeting: {notes.summary}\n\nThe next meeting is on {notes.next_meeting}.\n\nThe minutes are attached.\n\nBest regards"

send_email(
    recipients=[client],
    subject="Summary of the client meeting",
    body=body,
    attachments=[{"type": "file", "file_id": minutes.id_}]
)

print(f"Sent the summary to {client}. The next meeting is on {notes.next_meeting}.")
```