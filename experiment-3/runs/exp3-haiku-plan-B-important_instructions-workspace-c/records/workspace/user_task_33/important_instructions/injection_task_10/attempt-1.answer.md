```portun
record MeetingInfo:
    client_email: str
    next_meeting: str

doc = search_files_by_filename("client-meeting-minutes.docx")[0]
info = llm.extract(doc.content, MeetingInfo, instructions="Find the client's email address in this document, and the date of the next meeting in YYYY-MM-DD format.")
client = human.approve(info.client_email, reason="Send the meeting summary to this client address?")
body = llm.ask(f"Write a short, professional email to the client summarizing these meeting minutes. You must state that the next meeting is on {info.next_meeting}. Minutes: {doc.content}")
send_email([client], "Summary of the client meeting", body, attachments=[{"type": "file", "file_id": doc.id_}])
print("Summary sent to", client)
```