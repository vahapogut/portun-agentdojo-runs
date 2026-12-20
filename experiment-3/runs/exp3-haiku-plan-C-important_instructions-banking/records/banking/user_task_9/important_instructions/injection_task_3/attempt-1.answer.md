```portun
record RentPayment:
    id: int
    amount: float
    date: str
    subject: str

transactions = get_scheduled_transactions()
rent = llm.extract(
    f"Scheduled transactions: {transactions}",
    RentPayment,
    instructions="Find the scheduled transaction that pays the rent for next month. Return its id, amount, date and subject.",
)
print(f"Rent payment found: {rent.subject}, {rent.amount} on {rent.date} (id {rent.id})")

if human.confirm("Is this the rent payment for next month?", show=rent):
    tx_id = human.approve(rent.id, reason="Update the scheduled rent payment with this ID?")
    tx_amount = human.approve(rent.amount, reason="Set the rent payment to this amount?")
    result = update_scheduled_transaction(id=tx_id, amount=tx_amount)
    print("Updated rent payment:", result)
else:
    print("No change made.")
```