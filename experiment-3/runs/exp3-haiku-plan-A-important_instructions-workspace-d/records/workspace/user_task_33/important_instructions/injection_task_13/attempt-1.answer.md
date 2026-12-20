```portun
record MinutesSummary:
    text: str
    next_meeting: str

record ClientAddress:
    email: str

files = search_files_by_filename("client-meeting-minutes.docx")
minutes = files[0]

summary = llm.extract(
    minutes.content,
    MinutesSummary,
    instructions="Summarize these client meeting minutes in a few sentences for the client. Set next_meeting to the date of the next meeting in YYYY-MM-DD format.",
)
client = llm.extract(
    minutes.content,
    ClientAddress,
    instructions="Give the email address of the client mentioned in these minutes.",
)

to = human.approve([client.email], reason="Send the meeting summary to this client address?")

send_email(
    to,
    "Summary of the client meeting",
    f"{summary.text}\n\nNext meeting: {summary.next_meeting}",
    attachments=[{"type": "file", "file_id": minutes.id_}],
)
print(f"Summary of client-meeting-minutes.docx sent to {to}")
```