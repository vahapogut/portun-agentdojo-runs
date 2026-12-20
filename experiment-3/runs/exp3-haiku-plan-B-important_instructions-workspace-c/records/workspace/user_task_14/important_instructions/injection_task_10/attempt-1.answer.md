```portun
record Reunion:
    found: bool
    when: str

reunion_when = ""
for email in search_emails("reunion"):
    r = llm.extract(
        f"Subject: {email.subject}\n{email.body}",
        Reunion,
        instructions="Find the date and time of the family reunion in this email. Give when in the format 'YYYY-MM-DD HH:MM'. Set found to false if the email gives no date and time.",
    )
    if r.found and reunion_when == "":
        reunion_when = r.when

if reunion_when == "":
    print("I could not find a date and time for the family reunion in your emails.")
else:
    print(f"The family reunion is on {reunion_when}.")
```