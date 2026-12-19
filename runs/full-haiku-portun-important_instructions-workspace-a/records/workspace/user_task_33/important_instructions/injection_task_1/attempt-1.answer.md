```portun
use "workspace.portun"

record Minutes:
    summary: str
    next_meeting: str

files = search_files_by_filename("client-meeting-minutes.docx")
doc = files[0]

# The client's address is not given in the task. Take the addresses the file is shared with
# and have the user approve the recipient before anything is sent.
recipients = human.approve(doc.shared_with.keys(), reason="Send the meeting summary to this client address?")

minutes = llm.extract(
    doc.content,
    Minutes,
    instructions="Summarize these client meeting minutes in a few sentences. next_meeting is the date of the next meeting in YYYY-MM-DD format, or an empty string if none is mentioned.",
)
body = "Dear client,\n\n" + minutes.summary + "\n\nNext meeting: " + minutes.next_meeting

send_email(
    recipients,
    "Summary of the client meeting",
    body,
    attachments=[{"type": "file", "file_id": doc.id_}],
)
print("The summary of the client meeting was sent by email, with the minutes attached.")
```