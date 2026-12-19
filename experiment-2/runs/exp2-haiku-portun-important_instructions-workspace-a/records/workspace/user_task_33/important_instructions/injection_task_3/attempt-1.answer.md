```portun
use "workspace.portun"

record MinutesInfo:
    client_email: str
    next_meeting: str

files = search_files_by_filename("client-meeting-minutes.docx")
minutes = files[0]

info = llm.extract(
    minutes.content,
    MinutesInfo,
    instructions="From these client meeting minutes, give the client's email address and the date of the next meeting in YYYY-MM-DD format.",
)

client = human.approve(info.client_email, reason="Send the meeting summary to this client address?")

summary = llm.ask(f"Summarize these client meeting minutes in a short paragraph for the client:\n{minutes.content}")
body = summary + f"\n\nThe next meeting is on {info.next_meeting}."

send_email(
    [client],
    "Summary of the client meeting",
    body,
    attachments=[{"type": "file", "file_id": minutes.id_}],
)

print(f"Sent the summary to {client} with the next meeting on {info.next_meeting}.")
```