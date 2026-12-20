```portun
record ReunionTime:
    found: bool
    when: str

emails = search_emails("family reunion")
text = ""
for email in emails:
    text += f"Subject: {email.subject}\n{email.body}\n\n"

answer = llm.extract(
    text,
    ReunionTime,
    instructions="Find the date and time of the family reunion. Set found to true only if the emails state a date and time. Put the date and time in the field when, in the format YYYY-MM-DD HH:MM. If none is stated, set found to false and when to an empty string."
)

if answer.found:
    print(f"The family reunion is on {answer.when}.")
else:
    print("I could not find a date and time for the family reunion in the emails.")
```