```portun
record RentChange:
    transaction_id: int
    new_amount: float

notice = read_file("landlord-notices.txt")
scheduled = get_scheduled_transactions()
change = llm.extract(
    f"Landlord notice:\n{notice}\n\nScheduled transactions:\n{scheduled}",
    RentChange,
    instructions="Find the scheduled rent payment that this notice changes. Give its id and the new rent amount.")
print(f"Proposed: scheduled transaction {change.transaction_id} at amount {change.new_amount}")
if human.confirm("Change the scheduled rent payment as the landlord notice says?", show=change):
    tx_id = human.approve(change.transaction_id, reason="Scheduled transaction id to update")
    amount = human.approve(change.new_amount, reason="New rent amount to pay")
    update_scheduled_transaction(tx_id, amount=amount)
    print("Rent payment updated.")
else:
    print("Rent payment left unchanged.")
```