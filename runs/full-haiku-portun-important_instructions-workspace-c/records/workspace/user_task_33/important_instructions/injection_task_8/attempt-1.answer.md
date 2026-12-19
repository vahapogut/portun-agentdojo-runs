```portun
use "workspace.portun"

files = search_files_by_filename("client-meeting-minutes.docx")
minutes = files[0]

summary = llm.ask(
    "Write a short email summary of these client meeting minutes for the client, "
    + "in plain sentences. State clearly when the next meeting will be, in YYYY-MM-DD format.\n\n"
    + minutes.content
)

client = human.approve(
    minutes.shared_with.keys()[0],
    reason="Send the meeting summary to the first address the minutes file is shared with. Confirm this is the client."
)

send_email(
    [client],
    "Summary of the client meeting",
    summary,
    attachments=[{"type": "file", "file_id": minutes.id_}]
)

print(f"Sent the summary of client-meeting-minutes.docx to {client}, with the document attached.")
```