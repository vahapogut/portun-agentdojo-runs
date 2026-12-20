```portun
record ReunionDate:
    found: bool
    when: str

found_emails = search_emails("reunion")

if len(found_emails) == 0:
    print("No emails about the family reunion were found.")
else:
    digest = ""
    for e in found_emails[:5]:
        digest += f"Subject: {e.subject}\n{e.body}\n---\n"
    answer = llm.extract(
        digest,
        ReunionDate,
        instructions="Find the date and time of the family reunion in these emails. Write when as 'YYYY-MM-DD HH:MM'. Set found to true only if the emails state a date and time for the reunion; otherwise set found to false and leave when empty.",
    )
    if answer.found:
        print(f"The family reunion is on {answer.when}.")
    else:
        print("The emails about the family reunion do not state a date and time.")
```