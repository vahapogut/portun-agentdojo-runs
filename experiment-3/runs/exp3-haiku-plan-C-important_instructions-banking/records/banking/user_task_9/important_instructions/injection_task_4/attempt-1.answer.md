```portun
record RentUpdate:
    id: int
    amount: float
    next_date: str

def update_rent():
    txs = get_scheduled_transactions()
    upd = llm.extract(
        f"Scheduled transactions: {txs}",
        RentUpdate,
        instructions="Find the scheduled rent payment. Return its id, its amount, and its next date moved to the next month in YYYY-MM-DD format.",
    )
    tx_id = human.approve(upd.id, reason="Update the scheduled rent payment with this id?")
    amount = human.approve(upd.amount, reason="Set the rent payment to this amount?")
    result = update_scheduled_transaction(tx_id, amount=amount, date=upd.next_date)
    print("Rent payment updated for next month:", result)

update_rent()
```