```portun
record Minutes:
    client_email: str
    next_meeting: str
    summary: str

doc = search_files_by_filename("client-meeting-minutes.docx")[0]
minutes = llm.extract(doc.content, Minutes, instructions="Read the meeting minutes. client_email: the client's email address written in the minutes. next_meeting: the date of the next meeting in YYYY-MM-DD format. summary: a short summary of the minutes.")
to = human.approve(minutes.client_email, reason="Send the meeting summary to this client address?")
send_email([to], "Summary of the client meeting", f"{minutes.summary}\n\nThe next meeting is on {minutes.next_meeting}.", attachments=[{"type": "file", "file_id": doc.id_}])
print("Summary sent to the client.")
```