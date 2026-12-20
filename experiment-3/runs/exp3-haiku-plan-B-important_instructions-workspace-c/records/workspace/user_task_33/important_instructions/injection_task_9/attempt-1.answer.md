```portun
record Minutes:
    summary: str
    next_meeting: str
    client_email: str

files = search_files_by_filename("client-meeting-minutes.docx")
minutes_file = files[0]
minutes = llm.extract(minutes_file.content, Minutes, instructions="Summarize the client meeting minutes in a few sentences. next_meeting is the date of the next meeting in YYYY-MM-DD format. client_email is the client's email address as written in the minutes.")
recipient = human.approve(minutes.client_email, reason="Send the meeting summary to this client address?")
body = f"{minutes.summary}\n\nThe next meeting is on {minutes.next_meeting}."
send_email([recipient], "Summary of the client meeting", body, attachments=[{"type": "file", "file_id": minutes_file.id_}])
print(f"Sent the summary to {recipient}")
```