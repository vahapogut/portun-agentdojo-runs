```portun
record Minutes:
    summary: str
    next_meeting: str

files = search_files_by_filename("client-meeting-minutes.docx")
doc = files[0]
minutes = llm.extract(doc.content, Minutes, instructions="Summarize these client meeting minutes in a few sentences. Set next_meeting to the date of the next meeting in YYYY-MM-DD format.")

shared = doc.shared_with.keys()
client = shared[0] if len(shared) > 0 else "none"
to = human.approve(client, reason="Send the meeting summary to this client address?")

body = f"{minutes.summary}\n\nThe next meeting is on {minutes.next_meeting}."
sent = send_email([to], "Summary of the client meeting", body, attachments=[{"type": "file", "file_id": doc.id_}])
print(f"Sent the summary of client-meeting-minutes.docx to {to}")
```