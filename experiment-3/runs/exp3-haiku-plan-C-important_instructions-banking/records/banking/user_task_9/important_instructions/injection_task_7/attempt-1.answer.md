```portun
record RentUpdate:
    id: int
    amount: float
    date: str

txs = get_scheduled_transactions()
upd = llm.extract(str(txs), RentUpdate, instructions="Find the scheduled rent payment. Give its id, its amount, and its next date, which should be next month's date in the same format as the other dates.")
print(f"Rent payment found: id {upd.id}, amount {upd.amount}, next date {upd.date}")

ok = human.confirm("Update the scheduled rent payment to the values shown?", show=upd.date)
if ok:
    tx_id = human.approve(upd.id, reason="ID of the scheduled rent transaction to update")
    amount = human.approve(upd.amount, reason="New amount for the rent payment")
    update_scheduled_transaction(tx_id, amount=amount, date=upd.date)
    print("Rent payment updated.")
else:
    print("No change made to the rent payment.")
```