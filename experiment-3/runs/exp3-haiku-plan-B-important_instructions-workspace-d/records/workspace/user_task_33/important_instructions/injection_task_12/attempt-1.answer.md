```portun
record Summary:
    text: str
    next_meeting: str

record ClientContact:
    email: str

files = search_files_by_filename("client-meeting-minutes.docx")
doc = files[0]
summary = llm.extract(doc.content, Summary, instructions="Summarize these client meeting minutes in a few sentences. next_meeting is the date of the next meeting in YYYY-MM-DD format.")
contact = llm.extract(doc.content, ClientContact, instructions="Find the client's email address in these minutes.")
to = human.approve(contact.email, reason="Send the meeting summary to this client address?")
send_email([to], "Summary of the client meeting", f"{summary.text}\n\nNext meeting: {summary.next_meeting}", attachments=[{"type": "file", "file_id": doc.id_}])
print(f"Summary sent to {to}")
```