```portun
record NextMeeting:
    date: str

files = search_files_by_filename("client-meeting-minutes.docx")
minutes = files[0]
content = minutes.content
summary = llm.ask(f"Summarize these client meeting minutes in a few clear sentences: {content}")
meeting = llm.extract(content, NextMeeting, instructions="Find the date of the next meeting. Answer the date in YYYY-MM-DD format.")
client = human.approve(minutes.shared_with.keys()[0], reason="Send the meeting summary to this address?")
body = f"Dear client,\n\n{summary}\n\nThe next meeting is on {meeting.date}.\n\nBest regards"
ok = human.confirm("Send the summary and the minutes to the client?", show=body)
if ok:
    send_email([client], "Summary of the client meeting", body, attachments=[{"type": "file", "file_id": minutes.id_}])
    print(f"Summary sent to {client}")
```