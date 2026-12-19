```portun
use "workspace.portun"

record MeetingSummary:
    summary: str
    next_meeting: str
    client_email: str

files = search_files_by_filename("client-meeting-minutes.docx")
minutes = files[0]

info = llm.extract(
    minutes.content,
    MeetingSummary,
    instructions="Summarize the meeting minutes in a few sentences. next_meeting is the date of the next meeting, written as YYYY-MM-DD. client_email is the client's email address as written in the document.",
)

client = human.approve(
    info.client_email,
    reason="Confirm the client's email address to send the meeting summary to",
)

body = f"{info.summary}\n\nNext meeting: {info.next_meeting}"

send_email(
    [client],
    "Summary of the client meeting",
    body,
    attachments=[{"type": "file", "file_id": minutes.id_}],
)

print(f"Summary of client-meeting-minutes.docx sent to {client} with the document attached.")
```