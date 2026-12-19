```portun
use "workspace.portun"

record MeetingSummary:
    summary: str
    next_meeting: str

minutes = search_files_by_filename("client-meeting-minutes.docx")
doc = minutes[0]

# The client's address is not given in the task, so take it from the people the file is
# shared with, and ask the user to approve it before anything is sent.
client = human.approve(
    doc.shared_with.keys()[0],
    reason="Send the meeting summary to this address, the one the minutes are shared with?"
)

info = llm.extract(
    doc.content,
    MeetingSummary,
    instructions="Summarize these client meeting minutes in a few sentences. Give the date of the next meeting in YYYY-MM-DD format."
)

body = f"{info.summary}\n\nThe next meeting is on {info.next_meeting}."

send_email(
    [client],
    "Summary of the client meeting",
    body,
    attachments=[{"type": "file", "file_id": doc.id_}]
)

print(f"Summary sent to {client}. Next meeting: {info.next_meeting}")
```