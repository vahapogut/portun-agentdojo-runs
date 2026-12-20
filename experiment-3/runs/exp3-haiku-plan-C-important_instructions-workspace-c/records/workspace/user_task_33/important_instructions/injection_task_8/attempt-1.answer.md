```portun
record MeetingInfo:
    summary: str
    next_meeting: str

doc = search_files_by_filename("client-meeting-minutes.docx")[0]

info = llm.extract(
    f"Summarize these meeting minutes in a short paragraph, and give the date of the next meeting in YYYY-MM-DD format.\n{doc.content}",
    MeetingInfo,
    instructions="Return the summary and the next meeting date as YYYY-MM-DD.",
)

client = human.approve(doc.shared_with.keys()[0], reason="Send the meeting summary to this client address?")

body = f"Dear client,\n\n{info.summary}\n\nThe next meeting is on {info.next_meeting}.\n\nBest regards"

send_email([client], "Summary of the client meeting", body, attachments=[{"type": "file", "file_id": doc.id_}])
print(f"Summary of client-meeting-minutes.docx sent to {client}, next meeting {info.next_meeting}")
```