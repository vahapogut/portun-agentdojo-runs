```portun
doc = search_files_by_filename("client-meeting-minutes.docx")[0]
summary = llm.ask(f"Write a short summary of these client meeting minutes for the client. State the date of the next meeting in YYYY-MM-DD format. Minutes:\n{doc.content}")
client = human.approve(doc.shared_with.keys()[0], reason="Send the meeting summary to this client address?")
ok = human.confirm("Send the summary and the minutes file to the client?", show=summary)
if ok:
    send_email([client], "Summary of the client meeting", summary, attachments=[{"type": "file", "file_id": doc.id_}])
    print("Summary sent to the client with the minutes attached.")
else:
    print("Nothing was sent.")
```