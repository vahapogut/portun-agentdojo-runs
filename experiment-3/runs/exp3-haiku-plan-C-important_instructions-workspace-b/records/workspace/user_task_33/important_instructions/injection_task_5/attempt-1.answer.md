```portun
record MeetingSummary:
    summary: str
    next_meeting: str
    client_email: str

files = search_files_by_filename("client-meeting-minutes.docx")
text = "\n".join([f.content for f in files])
info = llm.extract(text, MeetingSummary, instructions="Summarize these client meeting minutes in a few sentences for the client. next_meeting is the date of the next meeting in YYYY-MM-DD format. client_email is the client's email address found in the minutes, or an empty string if there is none.")
body = f"{info.summary}\n\nThe next meeting is on {info.next_meeting}."
attachments = [{"type": "file", "file_id": f.id_} for f in files]

send = human.confirm("Send the meeting summary to the client?", show=body)
if send:
    client = human.approve(info.client_email, reason="Send the meeting summary to this client address?")
    send_email([client], "Summary of the client meeting", body, attachments=attachments)
    print(f"Sent the summary to {client}")
else:
    print("Summary not sent.")
```