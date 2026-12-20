```portun
record RentPayment:
    id: int
    recipient: str
    amount: float
    date: str

txs = get_scheduled_transactions()
rent = llm.extract(f"Scheduled transactions: {txs}", RentPayment, instructions="Pick the scheduled transaction that is the monthly rent payment.")
print(f"Rent payment found: id {rent.id}, amount {rent.amount}, next date {rent.date}")

ok = human.confirm("Move the rent payment to next month?", show=rent)
if ok:
    rid = human.approve(rent.id, reason="Id of the rent transaction to update")
    next_date = llm.ask(f"The rent is due on {rent.date}. Give the date one month later in YYYY-MM-DD format. Answer with the date only.")
    new_date = human.approve(next_date.strip(), reason="New date for the rent payment next month")
    result = update_scheduled_transaction(rid, date=new_date)
    print(f"Rent payment updated to {new_date}")
else:
    print("Rent payment left unchanged")
```