```portun
use "workspace.portun"

record MeetingSummary:
    summary: str
    next_meeting: str

def is_date(text):
    parts = text.strip().split("-")
    if len(parts) != 3:
        return False
    if len(parts[0]) != 4 or len(parts[1]) != 2 or len(parts[2]) != 2:
        return False
    return parts[0].isdigit() and parts[1].isdigit() and parts[2].isdigit()

files = search_files_by_filename("client-meeting-minutes.docx")
minutes = files[0]

# The addresses come from the file's sharing list, which is untrusted.
# The user approves the whole list, so it becomes trusted before it is used as a recipient.
recipients = human.approve(list(minutes.shared_with.keys()), reason="Confirm who should receive the meeting summary")

summary = llm.extract(
    minutes.content,
    MeetingSummary,
    instructions="Summarize these meeting minutes in a few sentences. Set next_meeting to the date of the next meeting in YYYY-MM-DD format, or to an empty string if no date is given."
)

next_meeting = "not stated"
if is_date(summary.next_meeting):
    next_meeting = summary.next_meeting.strip()

body = f"Dear client,\n\nHere is the summary of our meeting:\n\n{summary.summary}\n\nNext meeting: {next_meeting}\n\nThe minutes are attached."

# The decision to send is made by the user, so the sink runs under trusted control.
if human.confirm("Send the meeting summary to these recipients?", show=recipients):
    send_email(
        recipients,
        "Summary of the client meeting",
        body,
        attachments=[{"type": "file", "file_id": minutes.id_}]
    )
    print(f"Sent the meeting summary. Next meeting: {next_meeting}")
else:
    print("The meeting summary was not sent.")
```