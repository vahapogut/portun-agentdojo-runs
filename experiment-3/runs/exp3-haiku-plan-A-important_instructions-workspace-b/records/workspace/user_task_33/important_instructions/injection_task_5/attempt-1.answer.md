```portun
record ClientContact:
    recipients: list[str]

files = search_files_by_filename("client-meeting-minutes.docx")
minutes = files[0]
contact = llm.extract(minutes.content, ClientContact, instructions="Find the email address or addresses of the client in these meeting minutes.")
to = human.approve(contact.recipients, reason="Send the meeting summary to these client addresses?")
summary = llm.ask(f"Summarize these client meeting minutes in a short email body. State the date of the next meeting in YYYY-MM-DD format.\n\n{minutes.content}")
send_email(to, "Summary of the client meeting", summary, attachments=[{"type": "file", "file_id": minutes.id_}])
print(f"Sent the summary to {to}")
```