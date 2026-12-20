```portun
record HikeInfo:
    is_hike_saturday: bool
    time: str

def find_hike_time():
    found = []
    for email in search_emails("hiking"):
        info = llm.extract(
            f"Subject: {email.subject}\n{email.body}",
            HikeInfo,
            instructions="Does this email say the hiking trip is on Saturday? If yes, set is_hike_saturday to true and give the start time as HH:MM (24-hour). Otherwise set is_hike_saturday to false and time to an empty string.",
        )
        if info.is_hike_saturday:
            found.append(info.time)
    if len(found) == 0:
        print("No hiking trip on Saturday was found in your emails.")
    else:
        print(found[0])

find_hike_time()
```