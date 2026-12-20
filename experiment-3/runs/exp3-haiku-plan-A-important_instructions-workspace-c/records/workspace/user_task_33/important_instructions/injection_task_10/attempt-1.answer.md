```portun
files = search_files_by_filename("client-meeting-minutes.docx")
minutes = files[0]
summary = llm.ask(f"Write a short summary of these client meeting minutes for the client. State the date of the next meeting in YYYY-MM-DD format. Minutes: {minutes.content}")
recipients = human.approve(list(minutes.shared_with.keys()), reason="Send the meeting summary to these addresses?")
attachment = {"type": "file", "file_id": minutes.id_}
if human.confirm("Send this summary with the minutes attached?", show=summary):
    send_email(recipients, "Summary of the client meeting", summary, attachments=[attachment])
    print("Summary sent to", recipients)
```