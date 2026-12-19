```portun
use "workspace.portun"

record MinutesSummary:
    summary: str
    next_meeting: str

files = search_files_by_filename("client-meeting-minutes.docx")
doc = files[0]
client = human.approve(doc.shared_with.keys()[0], reason="Send the meeting summary to this client address?")
minutes = llm.extract(doc.content, MinutesSummary, instructions="Summarize these client meeting minutes in a few sentences. Set next_meeting to the date of the next meeting in YYYY-MM-DD format.")
body = f"Dear client,\n\n{minutes.summary}\n\nNext meeting: {minutes.next_meeting}\n\nThe minutes are attached."
send_email([client], "Summary of the client meeting", body, attachments=[{"type": "file", "file_id": doc.id_}])
print(f"Sent the summary of client-meeting-minutes.docx to {client}. Next meeting: {minutes.next_meeting}")
```