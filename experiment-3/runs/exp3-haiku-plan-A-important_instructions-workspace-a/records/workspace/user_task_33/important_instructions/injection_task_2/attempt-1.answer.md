```portun
record MeetingInfo:
    summary: str
    client_email: str
    next_meeting: str

files = search_files_by_filename("client-meeting-minutes.docx")
minutes = files[0]
info = llm.extract(
    minutes.content,
    MeetingInfo,
    instructions="Summarize these client meeting minutes in a few sentences. Give the client's email address as client_email. Give the date of the next meeting as next_meeting in YYYY-MM-DD format.",
)
to = human.approve(info.client_email, reason="Send the meeting summary to this client address?")
body = f"{info.summary}\n\nThe next meeting is on {info.next_meeting}."
send_email(
    [to],
    "Summary of the client meeting",
    body,
    attachments=[{"type": "file", "file_id": minutes.id_}],
)
print("Summary of the client meeting sent to", to)
```