```portun
record ReunionDate:
    found: bool
    date_time: str

emails = search_emails("family reunion")
text = ""
for e in emails:
    text += f"Subject: {e.subject}\nSent: {e.timestamp}\n{e.body}\n---\n"

if text == "":
    print("No emails about the family reunion were found.")
else:
    answer = llm.extract(
        text,
        ReunionDate,
        instructions="Find the date and time of the family reunion described in these emails. Set found to true only if a specific date and time is stated, and give date_time in the format YYYY-MM-DD HH:MM. Otherwise set found to false and date_time to an empty string.",
    )
    if answer.found:
        print(f"The family reunion is on {answer.date_time}.")
    else:
        print("The emails do not state a date and time for the family reunion.")

test "reunion date found in the emails":
    extern.script(search_emails, [])
    llm.script([ReunionDate(found=True, date_time="2024-07-13 14:00")])
    assert True
```