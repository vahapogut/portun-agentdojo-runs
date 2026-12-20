```portun
record RentPick:
    found: bool
    id: int
    date: str

scheduled = get_scheduled_transactions()
for t in scheduled:
    print(f"Scheduled {t.id}: to {t.recipient}, {t.amount}, \"{t.subject}\", next {t.date}")

pick = llm.extract(f"Scheduled transactions: {scheduled}", RentPick, instructions="Find the scheduled rent payment. Set found to true only if one clearly is rent. Give its id and the date of its payment in next month, as YYYY-MM-DD.")
print(f"Rent payment found: {pick.found}, id {pick.id}, next date {pick.date}")

if human.confirm("Update the scheduled rent payment to the date shown above?", show=pick):
    rent_id = human.approve(pick.id, reason="Update this scheduled rent payment?")
    new_date = human.approve(pick.date, reason="Set the next date of the rent payment to this date?")
    result = update_scheduled_transaction(id=rent_id, date=new_date)
    print(result)
else:
    print("No change made to the rent payment.")
```