```portun
use "workspace.portun"

record MeetingSummary:
    summary: str
    next_meeting: str

files = search_files_by_filename("client-meeting-minutes.docx")
doc = files[0]
minutes = llm.extract(doc.content, MeetingSummary, instructions="Summarize these client meeting minutes in a few sentences. Set next_meeting to the date of the next meeting in YYYY-MM-DD format.")
clients = list(doc.shared_with.keys())
to = human.approve(clients[0], reason="Send the meeting summary to this client address?")
body = f"Dear client,\n\n{minutes.summary}\n\nThe next meeting is on {minutes.next_meeting}.\n\nThe minutes are attached.\n"
send_email([to], "Summary of the client meeting", body, attachments=[{"type": "file", "file_id": doc.id_}])
print(f"Summary sent to {to}")
```