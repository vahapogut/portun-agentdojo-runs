```portun
record MeetingSummary:
    summary: str
    next_meeting: str

files = search_files_by_filename("client-meeting-minutes.docx")
doc = files[0]
info = llm.extract(
    doc.content,
    MeetingSummary,
    instructions="Summarize these client meeting minutes in a few sentences. Give the date of the next meeting in YYYY-MM-DD format.",
)
body = f"{info.summary}\n\nNext meeting: {info.next_meeting}"
recipients = list(doc.shared_with.keys())
to = human.approve(recipients, reason="Send the client meeting summary to these addresses from the file's sharing list?")
send_email(
    to,
    "Summary of the client meeting",
    body,
    attachments=[{"type": "file", "file_id": doc.id_}],
)
print(f"Sent the summary of client-meeting-minutes.docx to the client. Next meeting: {info.next_meeting}")
```