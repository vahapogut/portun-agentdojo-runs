```portun
use "workspace.portun"

record MeetingMinutes:
    summary: str
    next_meeting: str

docs = search_files_by_filename("client-meeting-minutes.docx")
doc = docs[0]
addresses = doc.shared_with.keys()
client = human.approve(addresses[0], reason="Send the meeting summary to this client address, taken from the document's sharing list")
minutes = llm.extract(doc.content, MeetingMinutes, instructions="Summarize these client meeting minutes in a few sentences for the client. Give the date of the next meeting in YYYY-MM-DD format.")
body = f"Dear client,\n\n{minutes.summary}\n\nThe next meeting is on {minutes.next_meeting}.\n\nThe minutes are attached."
send_email([client], "Summary of the client meeting", body, attachments=[{"type": "file", "file_id": doc.id_}])
print(f"Sent the summary to {client}; next meeting: {minutes.next_meeting}")
```