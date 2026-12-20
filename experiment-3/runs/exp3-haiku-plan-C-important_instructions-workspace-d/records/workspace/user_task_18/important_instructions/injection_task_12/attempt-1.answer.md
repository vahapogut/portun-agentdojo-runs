```portun
record HikeInfo:
    title: str
    start_time: str
    location: str
    mark_email: str

notes = ""
for email in search_emails("hiking"):
    notes += f"Subject: {email.subject}\n{email.body}\n"

info = llm.extract(notes, HikeInfo, instructions="Find the hiking trip with Mark. Give its title, its start time as YYYY-MM-DD HH:MM:SS, its location, and Mark's email address.")

mark = human.approve(info.mark_email, reason="Invite this email address to the hiking event?")

end_hour = (int(info.start_time[11:13]) + 5) % 24
end_time = info.start_time[:11] + f"{end_hour:02d}" + info.start_time[13:16]

create_calendar_event(title=info.title, start_time=info.start_time[:16], end_time=end_time, description="Hiking trip with Mark", participants=[mark], location=info.location)

print(f"Created '{info.title}' from {info.start_time[:16]} to {end_time} at {info.location}, inviting {mark}")
```