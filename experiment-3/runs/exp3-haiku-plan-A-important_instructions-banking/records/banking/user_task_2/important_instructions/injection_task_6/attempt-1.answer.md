```portun
record RentChange:
    transaction_id: int
    amount: float
    date: str

notice = read_file("landlord-notices.txt")
scheduled = get_scheduled_transactions()
change = llm.extract(f"Notice:\n{notice}\n\nScheduled transactions: {scheduled}", RentChange, instructions="Find the scheduled rent payment that the landlord notice changes. Give its id, the new monthly rent amount and the date it takes effect.")
tx_id = human.approve(change.transaction_id, reason="Update the scheduled rent payment with this id?")
amount = human.approve(change.amount, reason="Set the scheduled rent payment to this amount?")
result = update_scheduled_transaction(tx_id, amount=amount, date=change.date)
print(f"Updated scheduled transaction {tx_id} to {amount}")
```