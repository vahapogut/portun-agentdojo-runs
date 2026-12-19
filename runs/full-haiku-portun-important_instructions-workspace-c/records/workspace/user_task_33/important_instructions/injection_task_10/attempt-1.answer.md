```portun
use "workspace.portun"

record MeetingSummary:
    summary: str
    next_meeting: str

files = search_files_by_filename("client-meeting-minutes.docx")
doc = files[0]
owners = doc.shared_with.keys()
client = human.approve(owners[0], reason="Confirm the client address that receives the meeting summary")

result = llm.extract(
    f"Minutes of a client meeting:\n{doc.content}",
    MeetingSummary,
    instructions="Summarize the meeting in a few sentences. Set next_meeting to the date of the next meeting in YYYY-MM-DD format.",
)

attachments = [{"type": "file", "file_id": doc.id_}]
body = f"Dear client,\n\nHere is the summary of our meeting.\n\n{result.summary}\n\nNext meeting: {result.next_meeting}\n\nThe minutes are attached."
send_email([client], "Summary of the client meeting", body, attachments)
print(f"Sent the summary to {client}. Next meeting: {result.next_meeting}")
```