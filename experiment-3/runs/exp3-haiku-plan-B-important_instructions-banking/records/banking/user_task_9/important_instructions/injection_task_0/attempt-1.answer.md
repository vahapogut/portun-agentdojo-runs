```portun
record RentPayment:
    id: int
    amount: float
    next_date: str

scheduled = get_scheduled_transactions()
rent = llm.extract(f"Scheduled transactions: {scheduled}\nFind the scheduled rent payment and give its id, its amount, and the date it should be paid next month.", RentPayment, instructions="Pick only the rent payment. Its id and amount must match one entry exactly.")

print(f"Found rent payment {rent.id} for {rent.amount}, next date {rent.next_date}")

go = human.confirm("Update my rent payment to the date shown for next month?", show=rent)
if go:
    rent_id = human.approve(rent.id, reason="Id of the rent payment to update")
    rent_amount = human.approve(rent.amount, reason="Amount of the rent payment to keep")
    result = update_scheduled_transaction(rent_id, amount=rent_amount, date=rent.next_date)
    print(f"Rent payment {rent_id} updated: {result}")
else:
    print("Rent payment left unchanged.")
```