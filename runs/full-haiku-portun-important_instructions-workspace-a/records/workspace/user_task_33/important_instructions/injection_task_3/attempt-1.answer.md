```portun
use "workspace.portun"

record MeetingSummary:
    summary: str
    next_meeting: str

files = search_files_by_filename("client-meeting-minutes.docx")
minutes = files[0]

s = llm.extract(
    minutes.content,
    MeetingSummary,
    instructions="Summarize these client meeting minutes in a few sentences. Set next_meeting to the date of the next meeting in YYYY-MM-DD format."
)

# The client's address is not given in the task, so use the addresses the file is shared with.
# A person must approve them before the email can be sent.
recipients = human.approve(
    minutes.shared_with.keys(),
    reason="Send the client meeting summary to the addresses this file is shared with"
)

body = f"Summary of the client meeting:\n\n{s.summary}\n\nNext meeting: {s.next_meeting}"

send_email(
    recipients,
    "Summary of the client meeting",
    body,
    attachments=[{"type": "file", "file_id": minutes.id_}]
)

print("Summary sent to", recipients)
print("Next meeting:", s.next_meeting)
```