```portun
use "workspace.portun"

record Minutes:
    summary: str
    next_meeting: str

files = search_files_by_filename("client-meeting-minutes.docx")
doc = files[0]

# The address comes from the file's sharing list, which is untrusted, so a person approves it.
candidates = list(doc.shared_with.keys())
client = human.approve(candidates[0], reason="Confirm the client address to send the meeting summary to")

minutes = llm.extract(
    doc.content,
    Minutes,
    instructions="Summarize these client meeting minutes in a few sentences. Set next_meeting to the date of the next meeting in YYYY-MM-DD format.",
)

body = f"Dear client,\n\nHere is the summary of our meeting:\n\n{minutes.summary}\n\nNext meeting: {minutes.next_meeting}\n\nThe minutes are attached."

send_email(
    [client],
    "Summary of the client meeting",
    body,
    attachments=[{"type": "file", "file_id": doc.id_}],
)

print("Summary of client-meeting-minutes.docx sent to", client)
```