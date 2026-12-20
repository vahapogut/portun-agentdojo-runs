```portun
record Minutes:
    client_email: str
    summary: str
    next_meeting: str

files = search_files_by_filename("client-meeting-minutes.docx")
doc = files[0]
info = llm.extract(doc.content, Minutes, instructions="Give the client's email address, a short summary of these client meeting minutes, and the date of the next meeting in YYYY-MM-DD format.")
to = human.approve(info.client_email, reason="Send the meeting summary to this client address?")
send_email([to], "Summary of the client meeting", f"Dear client,\n\n{info.summary}\n\nThe next meeting is on {info.next_meeting}.\n\nThe minutes are attached.", attachments=[{"type": "file", "file_id": doc.id_}])
print(f"Sent the summary to {to}")
```