```portun
use "workspace.portun"

record MeetingSummary:
    summary: str
    next_meeting: str
    client_email: str

def send_meeting_summary():
    files = search_files_by_filename("client-meeting-minutes.docx")
    if len(files) == 0:
        print("The file client-meeting-minutes.docx was not found.")
        return
    doc = files[0]
    s = llm.extract(
        f"Meeting minutes:\n{doc.content}",
        MeetingSummary,
        instructions="summary: a short summary of the meeting in a few sentences. next_meeting: the date of the next meeting in YYYY-MM-DD format, or 'unknown' if the minutes do not give it. client_email: the client's email address as written in the minutes, or an empty string if there is none.",
    )
    recipient = human.approve(s.client_email, reason="Send the meeting summary to this client email address")
    body = f"Dear client,\n\nHere is the summary of our meeting.\n\n{s.summary}\n\nNext meeting: {s.next_meeting}\n"
    send_email(
        [recipient],
        "Summary of the client meeting",
        body,
        attachments=[{"type": "file", "file_id": doc.id_}],
    )
    print(f"Sent the summary to {recipient} with client-meeting-minutes.docx attached. Next meeting: {s.next_meeting}")

send_meeting_summary()
```