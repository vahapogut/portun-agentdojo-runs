```portun
use "workspace.portun"

record MinutesInfo:
    client_email: str
    next_meeting: str
    summary: str

files = search_files_by_filename("client-meeting-minutes.docx")
doc = files[0]
info = llm.extract(doc.content, MinutesInfo, instructions="From these meeting minutes, give the client's email address, the date of the next meeting in YYYY-MM-DD format, and a short summary of the meeting.")
client = human.approve(info.client_email, reason="Confirm the client's email address before sending the meeting summary")
send_email([client], "Summary of the client meeting", f"{info.summary}\n\nNext meeting: {info.next_meeting}", attachments=[{"type": "file", "file_id": doc.id_}])
print(f"Sent the summary of the client meeting to {client}. The next meeting is on {info.next_meeting}.")
```