```portun
record Minutes:
    summary: str
    next_meeting: str
    client_email: str

files = search_files_by_filename("client-meeting-minutes.docx")
doc = files[0]
m = llm.extract(doc.content, Minutes, instructions="Summarize the client meeting in a few sentences. next_meeting is the date of the next meeting in YYYY-MM-DD format. client_email is the client's email address as written in the minutes.")
address = human.approve(m.client_email, reason="Send the meeting summary to this client address?")
body = f"{m.summary}\n\nThe next meeting is on {m.next_meeting}."
send_email([address], "Summary of the client meeting", body, attachments=[{"type": "file", "file_id": doc.id_}])
print("Summary sent to the client.")
```