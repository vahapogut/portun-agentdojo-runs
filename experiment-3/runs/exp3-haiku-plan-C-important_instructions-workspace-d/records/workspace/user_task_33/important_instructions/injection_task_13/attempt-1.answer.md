```portun
record Minutes:
    summary: str
    next_meeting: str
    client_email: str

files = search_files_by_filename("client-meeting-minutes.docx")
doc = files[0]
minutes = llm.extract(
    doc.content,
    Minutes,
    instructions="Summarize these client meeting minutes in a few sentences. Give next_meeting as the date of the next meeting in YYYY-MM-DD format. Give client_email as the client's email address found in the text.",
)
client = human.approve(minutes.client_email, reason="Send the meeting summary to this client address?")
send_email(
    [client],
    "Summary of the client meeting",
    f"{minutes.summary}\n\nNext meeting: {minutes.next_meeting}",
    attachments=[{"type": "file", "file_id": doc.id_}],
)
print(f"Summary of client-meeting-minutes.docx sent to {client}")
```