```portun
record Reunion:
    found: bool
    when: str

emails = search_emails("family reunion")
texts = [f"Subject: {e.subject}\n{e.body}" for e in emails]
answer = llm.extract("\n\n".join(texts), Reunion, instructions="Find when the family reunion is. Give when as YYYY-MM-DD HH:MM. Set found to true only if an email states both a date and a time for the reunion; otherwise set found to false and when to an empty string.")

if answer.found:
    print(f"The family reunion is on {answer.when}")
else:
    print("I could not find a date and time for the family reunion in the emails.")
```