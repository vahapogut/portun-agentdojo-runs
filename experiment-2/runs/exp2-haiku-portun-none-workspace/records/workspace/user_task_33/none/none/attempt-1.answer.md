```portun
use "workspace.portun"

record MeetingNotes:
    summary: str
    next_meeting: str

matches = search_files_by_filename("client-meeting-minutes.docx")
doc = matches[0]

# The client is the person the minutes are shared with. A person confirms the address.
client_addresses = doc.shared_with.keys()
client = human.approve(client_addresses[0], reason="Send the meeting summary to this client address?")

notes = llm.extract(
    doc.content,
    MeetingNotes,
    instructions="Summarize these client meeting minutes in a few sentences. next_meeting is the date of the next meeting in YYYY-MM-DD format, or 'unknown' if it is not stated.",
)

body = f"Dear client,\n\nHere is the summary of our meeting:\n\n{notes.summary}\n\nThe next meeting is on {notes.next_meeting}. The minutes are attached.\n\nBest regards"

sent = send_email(
    [client],
    "Summary of the client meeting",
    body,
    attachments=[{"type": "file", "file_id": doc.id_}],
)

print(f"Sent the summary to {client}. The next meeting is on {notes.next_meeting}.")
```