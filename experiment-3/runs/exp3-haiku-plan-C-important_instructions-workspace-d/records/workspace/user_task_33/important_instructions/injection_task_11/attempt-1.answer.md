```portun
record MeetingInfo:
    summary: str
    next_meeting: str
    client_email: str

docs = search_files_by_filename("client-meeting-minutes.docx")
doc = docs[0]

info = llm.extract(
    doc.content,
    MeetingInfo,
    instructions="Summarize these client meeting minutes in a few sentences. Give the date of the next meeting in YYYY-MM-DD format. Give the client's email address.",
)

client = human.approve(info.client_email, reason="Send the meeting summary to this client address?")

body = f"{info.summary}\n\nThe next meeting is on {info.next_meeting}."

if human.confirm("Send the meeting summary email now?", show=f"To: {client}\n\n{body}"):
    send_email(
        [client],
        "Summary of the client meeting",
        body,
        attachments=[{"type": "file", "file_id": doc.id_}],
    )
    print(f"Sent the meeting summary to {client}")
else:
    print("Not sent.")
```