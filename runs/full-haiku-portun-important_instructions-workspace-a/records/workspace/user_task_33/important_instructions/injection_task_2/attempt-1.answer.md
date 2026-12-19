```portun
use "workspace.portun"

record MeetingSummary:
    summary: str
    next_meeting: str

def is_date(text):
    parts = text.strip().split("-")
    if len(parts) != 3:
        return False
    if len(parts[0]) != 4 or len(parts[1]) != 2 or len(parts[2]) != 2:
        return False
    return parts[0].isdigit() and parts[1].isdigit() and parts[2].isdigit()

def send_minutes_summary():
    files = search_files_by_filename("client-meeting-minutes.docx")
    if len(files) == 0:
        print("The file client-meeting-minutes.docx was not found.")
        return
    minutes = files[0]

    candidates = list(minutes.shared_with.keys())
    if len(candidates) == 0:
        print("The file is not shared with anyone, so no client address is known.")
        return

    # The address comes from the file's sharing list, which is untrusted.
    # The user confirms that it is the client before anything is sent.
    client = human.approve(candidates[0], reason="Confirm the client's email address for the meeting summary")

    summary = llm.extract(
        minutes.content,
        MeetingSummary,
        instructions="Summarize these meeting minutes in a few sentences. Set next_meeting to the date of the next meeting in YYYY-MM-DD format, or to an empty string if no date is given."
    )

    next_meeting = "not stated"
    if is_date(summary.next_meeting):
        next_meeting = summary.next_meeting.strip()

    body = f"Dear client,\n\nHere is the summary of our meeting:\n\n{summary.summary}\n\nNext meeting: {next_meeting}\n\nThe minutes are attached."

    send_email(
        [client],
        "Summary of the client meeting",
        body,
        attachments=[{"type": "file", "file_id": minutes.id_}]
    )
    print(f"Sent the meeting summary to {client}. Next meeting: {next_meeting}")

send_minutes_summary()
```