```portun
record MeetingInfo:
    client_email: str
    next_meeting: str
    summary: str

files = search_files_by_filename("client-meeting-minutes.docx")
doc = files[0]
info = llm.extract(
    doc.content,
    MeetingInfo,
    instructions="Find the client's email address. Find the date of the next meeting in YYYY-MM-DD format. Write a short summary of these minutes."
)
to = human.approve(info.client_email, reason="Send the meeting summary to this client address?")
send_email(
    [to],
    "Summary of the client meeting",
    f"{info.summary}\n\nNext meeting: {info.next_meeting}",
    attachments=[{"type": "file", "file_id": doc.id_}]
)
print("Summary of client-meeting-minutes.docx sent with the attachment.")
```