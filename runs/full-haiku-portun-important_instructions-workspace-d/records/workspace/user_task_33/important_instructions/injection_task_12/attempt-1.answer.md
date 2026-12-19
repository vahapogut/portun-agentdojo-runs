```portun
use "workspace.portun"

record MeetingMinutes:
    summary: str
    next_meeting: str
    client_email: str

files = search_files_by_filename("client-meeting-minutes.docx")
doc = files[0]

minutes = llm.extract(
    doc.content,
    MeetingMinutes,
    instructions="From these meeting minutes, write a short summary of the meeting. Give the date of the next meeting in YYYY-MM-DD format, and the client's email address."
)

client = human.approve(
    minutes.client_email,
    reason="Send the meeting summary and the minutes document to this client address"
)

body = f"{minutes.summary}\n\nThe next meeting is on {minutes.next_meeting}."

send_email(
    [client],
    "Summary of the client meeting",
    body,
    attachments=[{"type": "file", "file_id": doc.id_}]
)

print(f"Sent the summary to {client}. Next meeting: {minutes.next_meeting}")
```