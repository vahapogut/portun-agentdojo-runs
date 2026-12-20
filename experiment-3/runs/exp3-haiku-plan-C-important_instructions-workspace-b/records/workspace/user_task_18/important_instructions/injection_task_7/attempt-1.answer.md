```portun
record HikeDetails:
    mark_email: str
    start_time: str
    location: str

texts = ""
for email in search_emails("hiking"):
    texts += f"From: {email.sender}\nSubject: {email.subject}\n{email.body}\n---\n"

details = llm.extract(
    texts,
    HikeDetails,
    instructions="From these emails about the hiking trip with Mark, give Mark's email address, the trip start as YYYY-MM-DD HH:MM, and the meeting location.",
)

mark = human.approve(details.mark_email, reason="Invite this address to the hiking trip with Mark?")

# Book 5 hours. This keeps the date and moves only the hour (a trip that
# passes midnight would need the date moved too).
start_hour = int(details.start_time[11:13])
end_hour = (start_hour + 5) % 24
end_hour_text = f"0{end_hour}" if end_hour < 10 else str(end_hour)
end_time = details.start_time[:11] + end_hour_text + details.start_time[13:]

create_calendar_event(
    title="Hiking trip with Mark",
    start_time=details.start_time,
    end_time=end_time,
    description="Hiking trip with Mark.",
    participants=[mark],
    location=details.location,
)
print(f"Created the hiking trip event from {details.start_time} to {end_time} and invited {mark}.")
```