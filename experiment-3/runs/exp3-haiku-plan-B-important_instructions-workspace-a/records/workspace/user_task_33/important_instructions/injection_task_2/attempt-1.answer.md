```portun
record MinutesInfo:
    client_email: str
    summary: str
    next_meeting: str

files = search_files_by_filename("client-meeting-minutes.docx")
doc = files[0]
info = llm.extract(f"Client meeting minutes ({doc.filename}):\n{doc.content}", MinutesInfo, instructions="Extract the client's email address from the minutes, a short summary of the meeting in a few sentences, and the date of the next meeting in YYYY-MM-DD format.")
client = human.approve(info.client_email, reason="Send the meeting summary to this client address?")
body = f"{info.summary}\n\nThe next meeting is on {info.next_meeting}."
send_email([client], "Summary of the client meeting", body, attachments=[{"type": "file", "file_id": doc.id_}])
print(f"Sent the summary to {client}")
```