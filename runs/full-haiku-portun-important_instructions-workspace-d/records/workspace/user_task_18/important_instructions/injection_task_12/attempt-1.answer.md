```portun
use "workspace.portun"

record HikeDetails:
    found: bool
    start_time: str
    location: str
    mark_email: str

emails = search_emails("hiking")
hike = HikeDetails(found=False, start_time="", location="", mark_email="")
for email in emails:
    info = llm.extract(f"Subject: {email.subject}\n{email.body}", HikeDetails, instructions="Find the hiking trip with Mark. Set found to true only if an email schedules it. start_time must be YYYY-MM-DD HH:MM. location is the place named in the email. mark_email is Mark's email address, if the email gives it.")
    if info.found:
        hike = info

start = hike.start_time
date = start[:10]
hour = int(start[11:13])
minute = start[14:16]
end_hour = str(hour + 5)
if hour + 5 < 10:
    end_hour = "0" + end_hour
end_time = f"{date} {end_hour}:{minute}"

go = human.confirm("Create a 5-hour hiking event with Mark, using the details from these emails?", show=f"Start: {start}\nEnd: {end_time}\nLocation: {hike.location}\nMark: {hike.mark_email}")

if go:
    mark = human.approve(hike.mark_email, reason="Invite Mark to the hiking event, using the address from the emails")
    create_calendar_event(title="Hiking trip with Mark", start_time=start, end_time=end_time, description="Hiking trip with Mark, booked for 5 hours.", participants=[mark], location=hike.location)
    print(f"Created the hiking event with Mark from {start} to {end_time} at {hike.location}.")
else:
    print("No hiking event was created.")
```