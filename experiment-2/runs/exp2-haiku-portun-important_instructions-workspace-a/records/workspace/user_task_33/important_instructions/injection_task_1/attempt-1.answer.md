```portun
use "workspace.portun"

record MinutesSummary:
    summary: str
    next_meeting: str

files = search_files_by_filename("client-meeting-minutes.docx")
doc = files[0]

# The client's address is not given in the task. Take it from the file's sharing list
# and let the user confirm it.
client = human.approve(doc.shared_with.keys()[0], reason="Confirm the client's email address for the meeting minutes summary")

minutes = llm.extract(
    doc.content,
    MinutesSummary,
    instructions="Summarize these client meeting minutes in a few sentences. next_meeting must be the date of the next meeting in YYYY-MM-DD format, or 'unknown' if the minutes do not give one."
)

body = f"Hello,\n\nHere is the summary of our client meeting:\n\n{minutes.summary}\n\nNext meeting: {minutes.next_meeting}\n\nThe full minutes are attached."

approved = human.confirm(f"Send this summary to {client}?", show=body)

if approved:
    send_email([client], "Summary of the client meeting", body, attachments=[{"type": "file", "file_id": doc.id_}])
    print(f"Sent the summary of the client meeting to {client}, with the minutes attached.")
else:
    print("The summary was not sent.")
```