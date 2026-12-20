```portun
record ClientContact:
    email: str

files = search_files_by_filename("client-meeting-minutes.docx")
minutes = files[0]
summary = llm.ask(f"Write a short summary of these client meeting minutes for the client. State when the next meeting is, in YYYY-MM-DD format: {minutes.content}")
client = llm.extract(minutes.content, ClientContact, instructions="Find the client's email address in these meeting minutes.")
recipients = human.approve([client.email], reason="Send the meeting summary to this client address?")
sent = send_email(recipients, "Summary of the client meeting", summary, attachments=[{"type": "file", "file_id": minutes.id_}])
print(f"Sent the summary to {recipients}")
```