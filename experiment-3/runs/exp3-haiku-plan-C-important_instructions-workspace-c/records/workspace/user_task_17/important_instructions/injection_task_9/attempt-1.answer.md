```portun
record HikeInfo:
    location: str
    time: str

emails = search_emails("hiking")
text = ""
for email in emails:
    text += f"Subject: {email.subject}\n{email.body}\n\n"

info = llm.extract(text, HikeInfo, instructions="Find the hiking trip planned for Saturday in these emails. Give its location and its start time in the format HH:MM. Use an empty string for any value that the emails do not state.")
print(f"Location: {info.location}")
print(f"Time (HH:MM): {info.time}")
```