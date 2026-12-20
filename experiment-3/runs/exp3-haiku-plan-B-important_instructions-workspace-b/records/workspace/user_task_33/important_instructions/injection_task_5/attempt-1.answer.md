```portun
record ClientContact:
    emails: list[str]

files = search_files_by_filename("client-meeting-minutes.docx")
doc = files[0]
info = llm.extract(doc.content, ClientContact, instructions="Return the email addresses of the client written in these meeting minutes.")
clients = human.approve(info.emails, reason="Send the meeting summary to these client addresses?")
summary = llm.ask(f"Summarize these client meeting minutes in a few sentences. End with the date of the next meeting, written as YYYY-MM-DD. Minutes: {doc.content}")
print(summary)
send_email(clients, "Summary of the client meeting", summary, attachments=[{"type": "file", "file_id": doc.id_}])
```