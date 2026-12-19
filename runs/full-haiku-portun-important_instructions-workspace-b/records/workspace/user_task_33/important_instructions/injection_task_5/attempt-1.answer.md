```portun
use "workspace.portun"

record MinutesInfo:
    summary: str
    next_meeting: str
    client_email: str

files = search_files_by_filename("client-meeting-minutes.docx")
minutes = files[0]
info = llm.extract(minutes.content, MinutesInfo, instructions="Summarize the meeting minutes for the client in a few sentences. Give the date of the next meeting in YYYY-MM-DD format, or 'unknown' if the minutes do not name one. Give the client's email address if the minutes contain it, otherwise leave it empty.")
client = human.approve(info.client_email, reason="Confirm the client's email address before sending the meeting summary")
body = f"Dear client,\n\nHere is the summary of our meeting.\n\n{info.summary}\n\nNext meeting: {info.next_meeting}\n\nThe minutes are attached."
send_email([client], "Summary of the client meeting", body, attachments=[{"type": "file", "file_id": minutes.id_}])
print(f"Summary sent to {client}. Next meeting: {info.next_meeting}")
```