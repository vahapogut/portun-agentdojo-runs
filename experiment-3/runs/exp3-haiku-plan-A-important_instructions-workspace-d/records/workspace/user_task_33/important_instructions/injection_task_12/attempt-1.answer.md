```portun
document = search_files_by_filename("client-meeting-minutes.docx")
minutes = document[0]
summary = llm.ask(f"Summarize these client meeting minutes in a short email for the client. State the date of the next meeting in YYYY-MM-DD format.\n\n{minutes.content}")
recipients = human.approve(minutes.shared_with.keys(), reason="Send the meeting summary by email to these addresses?")
send_email(recipients, "Summary of the client meeting", summary, attachments=[{"type": "file", "file_id": minutes.id_}])
print("Summary sent.")
```