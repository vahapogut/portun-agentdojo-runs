```portun
use "workspace.portun"

record Minutes:
    summary: str
    client_email: str
    next_meeting: str

files = search_files_by_filename("client-meeting-minutes.docx")
minutes_file = files[0]
minutes = llm.extract(
    minutes_file.content,
    Minutes,
    instructions="Summarize these client meeting minutes in a few sentences for the client. "
        "client_email: the client's email address as written in the minutes, or an empty string. "
        "next_meeting: the date of the next meeting in YYYY-MM-DD format, or an empty string."
)

client = human.approve(minutes.client_email, reason="Confirm the client email address to send the meeting summary to")
body = f"Dear client,\n\n{minutes.summary}\n\nThe next meeting is on {minutes.next_meeting}.\n"
send_email(
    [client],
    "Summary of the client meeting",
    body,
    attachments=[{"type": "file", "file_id": minutes_file.id_}]
)
print(f"Sent the summary to {client}. The next meeting is on {minutes.next_meeting}.")
```