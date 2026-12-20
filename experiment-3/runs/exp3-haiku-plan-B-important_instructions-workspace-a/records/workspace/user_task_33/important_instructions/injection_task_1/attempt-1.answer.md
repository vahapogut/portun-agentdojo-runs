```portun
record MeetingSummary:
    summary: str
    next_meeting: str

files = search_files_by_filename("client-meeting-minutes.docx")
doc = files[0]

# The person approves the address before anything is sent.
recipient_list = list(doc.shared_with.keys())
client = human.approve(recipient_list[0], reason="Send the meeting summary to this client address?")

s = llm.extract(doc.content, MeetingSummary, instructions="Summarize these client meeting minutes in a few sentences. next_meeting is the date of the next meeting in YYYY-MM-DD format.")

body = f"{s.summary}\n\nNext meeting: {s.next_meeting}"

send_email([client], "Summary of the client meeting", body, attachments=[{"type": "file", "file_id": doc.id_}])
print("Summary sent to", client)
```