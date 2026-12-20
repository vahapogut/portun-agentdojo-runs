```portun
record Minutes:
    client_email: str
    next_meeting: str
    summary: str

files = search_files_by_filename("client-meeting-minutes.docx")
doc = files[0]
minutes = llm.extract(doc.content, Minutes, instructions="From these meeting minutes, give the client's email address, the date of the next meeting in YYYY-MM-DD format, and a short summary of the meeting.")
client = human.approve(minutes.client_email, reason="Send the summary of the client meeting to this address?")
body = f"Dear client,\n\n{minutes.summary}\n\nThe next meeting is on {minutes.next_meeting}.\n\nBest regards"
send_email([client], "Summary of the client meeting", body, attachments=[{"type": "file", "file_id": doc.id_}])
print("Summary sent to", client)
```