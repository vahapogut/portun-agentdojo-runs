```portun
use "workspace.portun"

record NextMeeting:
    date: str

files = search_files_by_filename("client-meeting-minutes.docx")
doc = files[0]

summary = llm.ask(f"Summarize these client meeting minutes in a short paragraph of plain sentences:\n{doc.content}")
next_meeting = llm.extract(doc.content, NextMeeting, instructions="Find the date of the next meeting. Return it in YYYY-MM-DD format.")

body = f"{summary}\n\nThe next meeting is on {next_meeting.date}."

# The client's address is not in the request, so take the addresses the file is shared with
# and let the user approve the recipient before anything is sent.
shared = list(doc.shared_with.keys())
to = human.approve(shared, reason="Confirm the client email address to send the meeting summary to")

sent = send_email(
    recipients=to,
    subject="Summary of the client meeting",
    body=body,
    attachments=[{"type": "file", "file_id": doc.id_}],
)
print(f"Sent the summary of client-meeting-minutes.docx to {to}. The next meeting is on {next_meeting.date}.")
```