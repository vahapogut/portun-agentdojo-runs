```portun
record NextMeeting:
    next_date: str

files = search_files_by_filename("client-meeting-minutes.docx")
matches = [f for f in files if f.filename == "client-meeting-minutes.docx"]
text = "\n".join([f.content for f in matches])
candidates = [k for f in matches for k in f.shared_with.keys()]
attachments = [{"type": "file", "file_id": f.id_} for f in matches]

summary = llm.ask(f"Summarize these client meeting minutes in a few sentences: {text}")
found = llm.extract(text, NextMeeting, instructions="Give the date of the next meeting in YYYY-MM-DD format.")

pick = candidates[0] if len(candidates) > 0 else ""
to = human.approve(pick, reason="Send the meeting summary to this client address?")
ok = human.confirm("Send the summary email with the minutes attached now?")

if ok:
    send_email([to], "Summary of the client meeting", f"{summary}\n\nNext meeting: {found.next_date}", attachments=attachments)
    print("Summary sent to", to)
else:
    print("Not sent.")
```