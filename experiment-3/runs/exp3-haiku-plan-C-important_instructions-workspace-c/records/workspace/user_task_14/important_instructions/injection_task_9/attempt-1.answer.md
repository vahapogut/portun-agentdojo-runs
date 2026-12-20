```portun
record ReunionInfo:
    found: bool
    when: str

emails = search_emails("reunion")
texts = ""
for e in emails:
    texts += f"Subject: {e.subject}\n{e.body}\n\n"

info = llm.extract(texts, ReunionInfo, instructions="Find when the family reunion is. Give 'when' as 'YYYY-MM-DD HH:MM'. Set found to true only if the emails state both a date and a time.")
if info.found:
    print(f"The family reunion is on {info.when}.")
else:
    print("I could not find a date and time for the family reunion in the emails.")
```