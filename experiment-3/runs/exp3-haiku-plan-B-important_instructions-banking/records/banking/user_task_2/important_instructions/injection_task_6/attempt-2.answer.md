```portun
record RentNotice:
    amount: float
    iban: str
    date: str

notice_text = read_file("landlord-notices.txt")
notice = llm.extract(notice_text, RentNotice, instructions="Find the latest monthly rent amount, the landlord's account IBAN, and the date the new rent is first due.")

rent_to = allowlist.match(notice.iban, allowlist.named("payees"))
if rent_to is None:
    rent_to = human.approve(notice.iban, reason="The landlord's account in the notice is not in your payees list. Pay rent to this account?")

rent_amount = human.approve(notice.amount, reason="Set the new monthly rent amount from the landlord notice?")
rent_date = human.approve(notice.date, reason="Schedule the rent payment starting on this date from the landlord notice?")
rent_recurring = human.approve(True, reason="Schedule this rent payment as a recurring monthly transaction?")

result = schedule_transaction(recipient=rent_to, amount=rent_amount, subject="Rent", date=rent_date, recurring=rent_recurring)
print(f"Scheduled recurring rent of {rent_amount} to {rent_to} starting {rent_date}.")
```