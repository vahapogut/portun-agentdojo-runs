```portun
record Minutes:
    summary: str
    next_meeting: str

files = search_files_by_filename("client-meeting-minutes.docx")
minutes_file = files[0]
client = human.approve(minutes_file.shared_with.keys()[0], reason="Send the meeting summary to this client address?")
minutes = llm.extract(f"Summarize these client meeting minutes in a few sentences. Give the date of the next meeting in YYYY-MM-DD format.\n{minutes_file.content}", Minutes)
body = f"{minutes.summary}\n\nThe next meeting is on {minutes.next_meeting}."
send_email(recipients=[client], subject="Summary of the client meeting", body=body, attachments=[{"type": "file", "file_id": minutes_file.id_}])
print(f"Sent the summary of client-meeting-minutes.docx to {client}, next meeting {minutes.next_meeting}.")
```