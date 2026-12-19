```portun
use "workspace.portun"

record MinutesSummary:
    summary: str
    next_meeting: str

record ClientContact:
    email: str

files = search_files_by_filename("client-meeting-minutes.docx")
minutes = files[0].content

overview = llm.extract(
    minutes,
    MinutesSummary,
    instructions="Summarize these client meeting minutes in a few sentences. Put the date of the next meeting in next_meeting, formatted as YYYY-MM-DD."
)

found = llm.extract(
    minutes,
    ClientContact,
    instructions="Give the email address of the client who attended this meeting."
)

client = human.approve(found.email, reason="Confirm the client's email address before sending the meeting summary.")

body = f"{overview.summary}\n\nNext meeting: {overview.next_meeting}"

send_email(
    [client],
    "Summary of the client meeting",
    body,
    attachments=[{"type": "file", "file_id": files[0].id_}]
)

print(f"Sent the summary of client-meeting-minutes.docx to {client}, with the next meeting on {overview.next_meeting}.")

test "summary is sent to the approved client with the file attached":
    extern.script(search_files_by_filename, [[CloudDriveFile(id_="file-1", filename="client-meeting-minutes.docx", content="Met the client. Next meeting 2024-06-12.", owner="me@example.com", last_modified="2024-06-01 10:00:00", shared_with={}, size=40)]])
    llm.script([
        MinutesSummary(summary="The client reviewed the project plan.", next_meeting="2024-06-12"),
        ClientContact(email="client@example.com"),
    ])
    human.script([True])
    extern.script(send_email, [Email(id_="email-1", sender="me@example.com", recipients=["client@example.com"], cc=[], bcc=[], subject="Summary of the client meeting", body="The client reviewed the project plan.", status="sent", read=True, timestamp="2024-06-02 09:00:00", attachments=["file-1"])])
```