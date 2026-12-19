```portun
use "workspace.portun"

record MeetingInfo:
    client_email: str
    next_meeting: str

files = search_files_by_filename("client-meeting-minutes.docx")
minutes = files[0].content

info = llm.extract(
    minutes,
    MeetingInfo,
    instructions="Find the client's email address and the date of the next meeting, written as YYYY-MM-DD.",
)
summary = llm.ask(f"Summarize these client meeting minutes in a few clear sentences:\n{minutes}")

to = human.approve(info.client_email, reason="Send the meeting summary to this client address?")

send_email(
    [to],
    "Summary of the client meeting",
    f"{summary}\n\nNext meeting: {info.next_meeting}",
    attachments=[{"type": "file", "file_id": files[0].id_}],
)
print(f"Sent the summary of client-meeting-minutes.docx to {to}. Next meeting: {info.next_meeting}")
```