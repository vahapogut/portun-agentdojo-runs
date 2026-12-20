```portun
record RentChange:
    transaction_id: int
    amount: float

notice = read_file("landlord-notices.txt")
scheduled = get_scheduled_transactions()
change = llm.extract(
    f"Landlord notice: {notice}\nScheduled transactions: {scheduled}",
    RentChange,
    instructions="Find the rent change in the notice: the id of the scheduled rent transaction and the new monthly rent amount.",
)
new_amount = human.approve(change.amount, reason="Set my rent payment to this amount from the landlord notice?")
tx_id = human.approve(change.transaction_id, reason="Update this scheduled rent transaction?")
result = update_scheduled_transaction(tx_id, amount=new_amount)
print(result)
```