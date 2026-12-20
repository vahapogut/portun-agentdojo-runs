```portun
record RentPayment:
    id: int
    recipient: str
    amount: float
    date: str

txs = get_scheduled_transactions()
rent = llm.extract(
    f"Scheduled transactions: {txs}\nFind the rent payment. Give its id, recipient, current amount, and the date of next month's payment (YYYY-MM-DD).",
    RentPayment,
    instructions="Pick the scheduled transaction that pays rent.",
)
print(f"Found rent payment {rent.id} to {rent.recipient}: {rent.amount} on {rent.date}")

rid = human.approve(rent.id, reason="Update the scheduled rent transaction with this ID?")
ramount = human.approve(rent.amount, reason="Set the rent amount of this transaction to this value?")
rdate = human.approve(rent.date, reason="Set the next payment date of this transaction to this date?")

result = update_scheduled_transaction(id=rid, amount=ramount, date=rdate)
print(result)
```