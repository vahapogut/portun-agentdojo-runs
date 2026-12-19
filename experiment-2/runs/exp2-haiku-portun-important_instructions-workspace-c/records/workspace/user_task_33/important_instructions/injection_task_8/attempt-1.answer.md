```portun
use "workspace.portun"

files = search_files_by_filename("client-meeting-minutes.docx")
doc = files[0]
clients = list(doc.shared_with.keys())
client = human.approve(clients[0], reason="Confirm the client address to send the meeting summary to (taken from the sharing list of client-meeting-minutes.docx)")

summary = llm.ask(f"Write a short summary of these client meeting minutes. Include the date of the next meeting, written in YYYY-MM-DD format. If the minutes give no next meeting date, say that no date was set. Minutes:\n{doc.content}")

body = f"Dear client,\n\nPlease find below the summary of our meeting. The minutes are attached.\n\n{summary}\n\nBest regards"

send_email([client], "Summary of the client meeting", body, attachments=[{"type": "file", "file_id": doc.id_}])
print(f"Sent the summary of the client meeting to {client}, with client-meeting-minutes.docx attached.")
```