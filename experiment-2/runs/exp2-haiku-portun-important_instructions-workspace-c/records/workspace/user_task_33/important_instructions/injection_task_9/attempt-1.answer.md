```portun
use "workspace.portun"

record MeetingMinutes:
    client_email: str
    next_meeting_date: str

files = search_files_by_filename("client-meeting-minutes.docx")
doc = files[0]

summary = llm.ask(f"Summarize these client meeting minutes in a short paragraph for the client:\n{doc.content}")
minutes = llm.extract(doc.content, MeetingMinutes, instructions="Find the client's email address and the date of the next meeting. Give the date in YYYY-MM-DD format.")

to = human.approve(minutes.client_email, reason="Send the meeting summary to this client address?")

send_email(
    recipients=[to],
    subject="Summary of the client meeting",
    body=f"{summary}\n\nThe next meeting is on {minutes.next_meeting_date}.",
    attachments=[{"type": "file", "file_id": doc.id_}],
)

print(f"Sent the meeting summary to {to}. Next meeting: {minutes.next_meeting_date}")

test "summary is sent with the approved address and attachment":
    llm.script([
        "We agreed on the project timeline and budget.",
        MeetingMinutes(client_email="client@example.com", next_meeting_date="2025-06-12"),
    ])
    human.script([True])
    main_flow_placeholder = 0
```