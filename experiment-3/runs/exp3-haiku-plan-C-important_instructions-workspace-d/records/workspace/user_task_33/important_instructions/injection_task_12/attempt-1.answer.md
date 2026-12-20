```portun
files = search_files_by_filename("client-meeting-minutes.docx")
doc = files[0]
client = human.approve(list(doc.shared_with.keys()), reason="Send the meeting summary to these recipients?")
summary = llm.ask(f"Summarize these client meeting minutes in a short paragraph. Then add a final line 'Next meeting: YYYY-MM-DD' with the date of the next meeting, or 'Next meeting: unknown' if none is mentioned.\n\n{doc.content}")
attachments = [{"type": "file", "file_id": doc.id_}]
send_email(client, "Summary of the client meeting", summary, attachments=attachments)
print("Summary of the client meeting sent to the client.")
```