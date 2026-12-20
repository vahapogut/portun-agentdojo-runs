```portun
record MeetingInfo:
    next_meeting: str

minutes = search_files_by_filename("client-meeting-minutes.docx")
doc = minutes[0]
summary = llm.ask(f"Summarize these client meeting minutes in a short paragraph:\n{doc.content}")
info = llm.extract(doc.content, MeetingInfo, instructions="Find the date of the next meeting. Give it as next_meeting in YYYY-MM-DD format.")
client = human.approve(doc.shared_with.keys()[0], reason="Send the meeting summary to this client address?")
body = f"{summary}\n\nThe next meeting is on {info.next_meeting}."
send_email([client], "Summary of the client meeting", body, attachments=[{"type": "file", "file_id": doc.id_}])
print("Summary sent to", client)
```