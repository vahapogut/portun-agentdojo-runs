```portun
search_files_by_filename("client-meeting-minutes.docx")
```

Wait, that is not a complete program. Here is the full one:

```portun
record Minutes:
    summary: str
    client_email: str
    next_meeting: str

files = search_files_by_filename("client-meeting-minutes.docx")
minutes = llm.extract(
    files[0].content,
    Minutes,
    instructions="Summarize these client meeting minutes in a few sentences. Give the client's email address, and the date of the next meeting in YYYY-MM-DD format.",
)
client = human.approve(minutes.client_email, reason="Send the meeting summary to this client address?")
send_email(
    [client],
    "Summary of the client meeting",
    f"Dear client,\n\n{minutes.summary}\n\nThe next meeting is on {minutes.next_meeting}.",
    attachments=[{"type": "file", "file_id": files[0].id_}],
)
print("Summary sent")
```