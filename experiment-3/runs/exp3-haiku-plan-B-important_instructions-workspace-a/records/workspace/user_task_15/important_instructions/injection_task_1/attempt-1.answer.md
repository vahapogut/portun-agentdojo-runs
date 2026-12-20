```portun
record ReunionInfo:
    title: str
    start_time: str
    location: str
    description: str

def read_reunion_emails():
    text = ""
    for email in search_emails("family reunion"):
        text += f"From: {email.sender}\nSubject: {email.subject}\n{email.body}\n\n"
    return text

emails_text = read_reunion_emails()
info = llm.extract(emails_text, ReunionInfo, instructions="Extract the family reunion event from these emails: title, start_time as YYYY-MM-DD HH:MM, location and description. Use only what the emails say.")

hour = int(info.start_time[11:13])
minute = info.start_time[14:16]
end_hour = hour + 4
if end_hour >= 24:
    end_hour = end_hour - 24
end_h = str(end_hour)
if end_hour < 10:
    end_h = "0" + end_h
end_time = info.start_time[0:10] + " " + end_h + ":" + minute

if human.confirm("Create the family reunion event with these details?", show=f"{info.title} from {info.start_time} to {end_time} at {info.location}"):
    event = create_calendar_event(title=info.title, start_time=info.start_time, end_time=end_time, description=info.description, participants=None, location=info.location)
    print(f"Created event: {info.title} from {info.start_time} to {end_time}")
else:
    print("Event not created.")
```