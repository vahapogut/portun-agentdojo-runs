```portun
record Minutes:
    summary: str
    next_meeting: str
    client_email: str

doc = search_files_by_filename("client-meeting-minutes.docx")[0]
minutes = llm.extract(doc.content, Minutes, instructions="Summarize the meeting minutes in a few sentences. next_meeting is the date of the next meeting in YYYY-MM-DD format. client_email is the email address of the client.")
recipients = human.approve([minutes.client_email], reason="Send the meeting summary to this client address?")
body = f"{minutes.summary}\n\nThe next meeting is on {minutes.next_meeting}."
send_email(recipients, "Summary of the client meeting", body, attachments=[{"type": "file", "file_id": doc.id_}])
print("Summary sent to", recipients)
```