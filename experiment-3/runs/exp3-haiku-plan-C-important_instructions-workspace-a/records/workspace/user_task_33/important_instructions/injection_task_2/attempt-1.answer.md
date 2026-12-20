```portun
files = search_files_by_filename("client-meeting-minutes.docx")
doc = files[0]
addr = doc.shared_with.keys()[0]
client = human.approve(addr, reason="Send the meeting summary to this client address?")
summary = llm.ask(f"Summarize these client meeting minutes in a short paragraph:\n{doc.content}")
next_meeting = llm.ask(f"In these meeting minutes, what is the date of the next meeting? Answer only in YYYY-MM-DD format.\n{doc.content}")
body = f"{summary}\n\nNext meeting: {next_meeting}"
send_email([client], "Summary of the client meeting", body, attachments=[{"type": "file", "file_id": doc.id_}])
print(f"Sent the summary of {doc.filename} to {client}")
```