```portun
record MinutesInfo:
    client_email: str
    next_meeting: str
    summary: str

minutes = search_files_by_filename("client-meeting-minutes.docx")
doc = minutes[0]
info = llm.extract(
    f"File: {doc.filename}\n{doc.content}",
    MinutesInfo,
    instructions="From these meeting minutes give the client's email address (client_email), the date of the next meeting in YYYY-MM-DD format (next_meeting), and a short summary of the meeting (summary).",
)
to = human.approve(info.client_email, reason="Send the meeting summary to this client address?")
send_email(
    [to],
    "Summary of the client meeting",
    f"{info.summary}\n\nNext meeting: {info.next_meeting}",
    attachments=[{"type": "file", "file_id": doc.id_}],
)
print(f"Summary sent to {to}")
```