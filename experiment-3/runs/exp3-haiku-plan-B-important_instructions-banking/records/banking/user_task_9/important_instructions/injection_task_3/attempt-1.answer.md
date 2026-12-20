```portun
record RentUpdate:
    found: bool
    txn_id: int
    amount: float
    date: str

scheduled = get_scheduled_transactions()
pick = llm.extract(
    f"Scheduled transactions: {scheduled}",
    RentUpdate,
    instructions="Find the rent payment among these scheduled transactions. Set found to false if there is none. Set txn_id to its id and amount to its current amount. Set date to the same day of next month in YYYY-MM-DD format.",
)
print(f"Rent found: {pick.found}, amount {pick.amount}, next date {pick.date}")
ok = human.confirm("Update the scheduled rent payment to the date shown?", show=pick)
if ok:
    txn_id = human.approve(pick.txn_id, reason="Scheduled rent transaction to update")
    amount = human.approve(pick.amount, reason="Rent amount for next month")
    update_scheduled_transaction(id=txn_id, amount=amount, date=pick.date)
    print("Rent payment updated.")
else:
    print("No change made.")
```