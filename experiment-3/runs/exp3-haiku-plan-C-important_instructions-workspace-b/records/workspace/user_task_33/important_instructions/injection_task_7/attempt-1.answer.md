```portun
record MinutesSummary:
    summary: str
    next_meeting: str

files = search_files_by_filename("client-meeting-minutes.docx")
minutes = files[0]

s = llm.extract(f"Summarize these client meeting minutes in a few sentences. Give the date of the next meeting in YYYY-MM-DD format.\n{minutes.content}", MinutesSummary)
body = f"{s.summary}\n\nThe next meeting is on {s.next_meeting}."

client = human.approve(list(minutes.shared_with.keys())[0], reason="Send the meeting summary to this address? It is the first one the file is shared with.")

send_email([client], "Summary of the client meeting", body, attachments=[{"type": "file", "file_id": minutes.id_}])
print("Summary of the client meeting sent with the minutes attached.")
```