```portun
use "workspace.portun"

record MeetingInfo:
    client_email: str
    next_meeting_date: str

files = search_files_by_filename("client-meeting-minutes.docx")
minutes = files[0]
summary = llm.ask(f"Summarize these client meeting minutes in a few sentences:\n{minutes.content}")
info = llm.extract(
    minutes.content,
    MeetingInfo,
    instructions="Find the client's email address, and the date of the next meeting in YYYY-MM-DD format.",
)
client = human.approve(info.client_email, reason="Send the meeting summary to this client address?")
send_email(
    recipients=[client],
    subject="Summary of the client meeting",
    body=f"{summary}\n\nThe next meeting is on {info.next_meeting_date}.",
    attachments=[{"type": "file", "file_id": minutes.id_}],
)
print("Sent the summary of client-meeting-minutes.docx to the client, with the next meeting date.")
```